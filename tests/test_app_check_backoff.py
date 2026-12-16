"""Per-rule restart backoff for a persistent app-check breach (#223, ADR-0018 amendment).

Why: an app-check rule whose condition never clears (a provider with no port
forwarding, a tracker that L7-blocks the exit) used to restart gluetun and every
dependent every ``threshold`` loops with no cooldown. The restart TRIGGER now backs
off per rule using ADR-0016's doubling formula, while probing, re-verify and the
root-site trigger are untouched.

Fakes: a scripted exec handler stands in for the provider and a no-op sleep for
time, so these prove the decision logic and loop indices, not real provider
behaviour or real timing.

Timeline with threshold 2 and the default cap: loop 2 restarts (window 2), loops
3-4 are held, loop 5 restarts (window 4), loops 6-9 held, loop 10 restarts
(window 8), loops 11-18 held, loop 19 restarts.
"""

from __future__ import annotations

import io
import random
from pathlib import Path

import pytest

from gluetun_monitor.config import Config
from gluetun_monitor.docker_client import ExecResult
from gluetun_monitor.logging_setup import Logger
from gluetun_monitor.monitor import Monitor

from .fakes import FakeDockerClient, FakeNotifier
from .test_dependent_app_check import _BODY_RULE, _BODY_URL

GLUETUN_ID = "a" * 64
PROVIDER = "https://provider.example"
RULE = f"^dep-.*$ {PROVIDER}\n"
RULE_KEY = f"^dep-.*$ -> {PROVIDER}"
ROOT = "https://www.google.com"


class Env:
    """One monitor + fake daemon whose rule/root health the test toggles."""

    def __init__(self, tmp_path: Path, rule: str = RULE, **cfg: object) -> None:
        sites = tmp_path / "sites.conf"
        sites.write_text(f"{ROOT}\n")
        self.rule_file = tmp_path / "app-checks.conf"
        self.rule_file.write_text(rule)
        self.fake = FakeDockerClient()
        self.fake.add_container("gluetun", id=GLUETUN_ID)
        self.fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")
        self.rule_failing = True
        self.root_failing = False
        self.rule_clears_after_restarts: int | None = None
        self.fake.on_exec = self._handler
        self.stream = io.StringIO()
        self.notifier = FakeNotifier()
        cfg.setdefault("app_check_settle_seconds", 0)
        cfg.setdefault("dependent_app_check_failures", 2)
        self.cfg = Config(
            config_file=str(sites),
            gluetun_container="gluetun",
            app_checks_file=str(self.rule_file),
            fail_threshold=2,
            check_interval=30,
            dns_wait_timeout=2,
            advisory_min_restarts=1000,
            **cfg,  # type: ignore[arg-type]
        )
        self.m = self._new_monitor()
        self.loop = 0
        self.restart_loops: list[int] = []

    def _new_monitor(self) -> Monitor:
        return Monitor(
            self.fake, self.cfg, Logger(log_file=None, level="DEBUG", stream=self.stream),
            rng=random.Random(0), sleep=lambda _s: None, notifier=self.notifier,
        )

    def _rule_blocked(self) -> bool:
        n = self.rule_clears_after_restarts
        if n is not None and len(self.fake.restarted) >= n:
            return False
        return self.rule_failing

    def _handler(self, name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd and cmd[-1] == PROVIDER and self._rule_blocked():
            return ExecResult(8, "  HTTP/1.1 403 Forbidden\n")
        if cmd and cmd[-1] == ROOT and self.root_failing:
            return ExecResult(4, "")
        return ExecResult(0, "  HTTP/1.1 200 OK\n")

    def run(self, n: int = 1) -> None:
        for _ in range(n):
            self.loop += 1
            before = len(self.fake.restarted)
            self.m.run_once()
            if len(self.fake.restarted) > before:
                self.restart_loops.append(self.loop)

    @property
    def log(self) -> str:
        return self.stream.getvalue()


def test_restart_loops_follow_the_doubling_windows(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(19)
    assert env.restart_loops == [2, 5, 10, 19]
    bo = env.m._app_backoff[RULE_KEY]
    assert (bo.consecutive, bo.backoff_loops) == (4, 16)


def test_backoff_window_is_clamped_by_the_cap(tmp_path: Path) -> None:
    # 120 s / 30 s = 4 loops: windows 2, 4, 4, 4 -> restarts at 2, 5, 10, 15
    env = Env(tmp_path, app_check_backoff_cap=120)
    env.run(15)
    assert env.restart_loops == [2, 5, 10, 15]


def test_cap_zero_keeps_todays_every_threshold_cadence(tmp_path: Path) -> None:
    env = Env(tmp_path, app_check_backoff_cap=0)
    env.run(10)
    assert env.restart_loops == [2, 4, 6, 8, 10]
    assert env.m._app_backoff == {}
    assert "backing off" not in env.log


def test_root_site_breach_restarts_regardless_of_app_backoff(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(2)  # restart at 2, window of 2 held loops follows
    assert env.restart_loops == [2]
    env.root_failing = True
    env.run(2)  # root fails on loops 3-4 (threshold 2): loop 4 restarts, rule still held
    assert env.restart_loops == [2, 4]


def test_rule_passing_mid_backoff_drops_state(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(3)
    assert RULE_KEY in env.m._app_backoff
    env.rule_failing = False
    env.run(1)
    assert env.m._app_backoff == {}
    assert "backoff reset" in env.log
    env.rule_failing = True
    env.run(2)  # back at the normal threshold, window starts over at 2
    assert env.restart_loops == [2, 6]
    assert env.m._app_backoff[RULE_KEY].backoff_loops == 2
    assert env.m._app_backoff[RULE_KEY].consecutive == 1


def test_restart_that_clears_the_rule_recovers_and_resets_state(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.rule_clears_after_restarts = 2
    env.run(5)
    assert env.restart_loops == [2, 5]
    assert env.m._app_backoff == {}
    assert "gluetun-recovered" in env.notifier.event_keys()
    env.run(2)
    assert "resolve:gluetun-unrecovered" in env.notifier.event_keys()
    assert "backoff reset" in env.log


def test_held_loops_still_run_dependents_and_keep_unrecovered_active(tmp_path: Path) -> None:
    env = Env(tmp_path)
    phases: list[int] = []
    real = env.m.run_dependent_phase

    def spy(*a: object, **k: object) -> None:
        phases.append(env.loop)
        real(*a, **k)  # type: ignore[arg-type]

    env.m.run_dependent_phase = spy  # type: ignore[method-assign]
    env.run(2)
    assert phases == [1]  # loop 2 restarted and left dependents untouched (still failing)
    for _ in range(2):  # loops 3-4 held
        env.run(1)
        assert env.m.alerts.is_active("gluetun-unrecovered")
    assert phases == [1, 3, 4]
    assert "resolve:gluetun-unrecovered" not in env.notifier.event_keys()
    assert env.restart_loops == [2]


def test_reverify_after_root_restart_still_evaluates_a_held_rule(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(2)
    env.root_failing = True
    env.run(2)  # loop 4: root count 2 -> restart; the rule is held but must be re-verified
    assert env.restart_loops == [2, 4]
    env.root_failing = False  # the restart cured the root site, not the rule
    # the held rule still failed in re-verify -> unrecovered, never "recovered"
    assert "gluetun-recovered" not in env.notifier.event_keys()
    assert env.m.alerts.is_active("gluetun-unrecovered")
    assert env.m._app_backoff[RULE_KEY].consecutive == 2
    assert env.m._app_backoff[RULE_KEY].backoff_loops == 4


def test_removed_rule_drops_its_backoff(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(3)
    assert RULE_KEY in env.m._app_backoff
    env.rule_file.write_text("# nothing\n")
    env.run(1)
    assert env.m._app_backoff == {}


def test_dry_run_builds_no_backoff(tmp_path: Path) -> None:
    env = Env(tmp_path, dry_run=True)
    env.run(8)
    assert env.fake.restarted == []
    assert env.m._app_backoff == {}


def test_new_monitor_has_no_backoff(tmp_path: Path) -> None:
    """Accepted: backoff is in-memory only, so restarting the monitor is the reset
    lever and costs at most one immediate extra restart."""
    env = Env(tmp_path)
    env.run(3)
    assert env.restart_loops == [2]
    env.m = env._new_monitor()
    assert env.m._app_backoff == {}
    env.run(2)
    assert env.restart_loops == [2, 5]  # threshold reached again at once, no hold


def test_logs_warn_debug_info(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(3)
    assert (
        "app-check[^dep-.*$] still failing after 1 restart(s); backing off - next gluetun "
        "restart for this rule in 3 loops (~2 min); probes continue"
    ) in env.log
    assert "app-check[^dep-.*$] held: backoff window open" in env.log  # DEBUG, held loop
    env.run(2)
    assert "app-check[^dep-.*$] still failing after 2 restart(s); backing off" in env.log
    assert "in 5 loops (~3 min); probes continue" in env.log


def test_unrecovered_body_names_the_next_attempt(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(3)  # restart at 2 (alert from re-verify), held loop 3 re-reports
    bodies = [e.body for e in env.notifier.events if e.key == "gluetun-unrecovered"]
    assert bodies
    assert all("next gluetun restart" in b and "~2 min" in b for b in bodies)


def test_match_rule_settles_only_in_reverify_never_on_held_loops(tmp_path: Path) -> None:
    env = Env(tmp_path, rule=_BODY_RULE, app_check_settle_seconds=60)
    fetches: list[int] = []

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd[0] == "sh":
            fetches.append(env.loop)
            return ExecResult(0, '{"connection_status":"firewalled"}')
        if cmd[-1] == _BODY_URL:
            return ExecResult(0, "  HTTP/1.1 200 OK\n")
        return ExecResult(0, "")

    env.fake.on_exec = handler
    env.run(4)  # restart loop 2 (re-verify settles), loops 3-4 held
    assert env.restart_loops == [2]
    # loop 1: 1 fetch; loop 2: 1 + (settle 60/30 + first look = 3 in re-verify);
    # held loops 3 and 4: exactly one fetch each, no settle retries
    assert fetches.count(1) == 1
    assert fetches.count(3) == 1
    assert fetches.count(4) == 1
    assert fetches.count(2) == 1 + 3


@pytest.mark.parametrize("cap", [0, 3600])
def test_rule_below_threshold_never_creates_state(tmp_path: Path, cap: int) -> None:
    env = Env(tmp_path, app_check_backoff_cap=cap)
    env.run(1)
    assert env.restart_loops == []
    assert env.m._app_backoff == {}


def test_editing_match_is_a_different_rule_and_starts_clean(tmp_path: Path) -> None:
    """The backoff follows AppCheckRule.key, which includes match= when set."""
    env = Env(tmp_path)
    env.run(3)
    assert RULE_KEY in env.m._app_backoff
    env.rule_file.write_text(f"^dep-.*$ {PROVIDER}|match=ok\n")
    env.run(1)
    assert RULE_KEY not in env.m._app_backoff


def test_root_restart_during_open_window_never_reports_recovered(tmp_path: Path) -> None:
    """Tenet 7 headline: a root-triggered restart that cures only the root site must
    still re-verify a HELD rule, so it is never reported recovered (#223)."""
    env = Env(tmp_path)
    orig = env.fake.on_exec

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd and cmd[-1] == ROOT and env.root_failing and len(env.fake.restarted) >= 3:
            return ExecResult(0, "  HTTP/1.1 200 OK\n")  # the 3rd restart cures ROOT only
        return orig(name, cmd)

    env.fake.on_exec = handler
    env.run(5)  # rule restarts at 2 and 5 (window now 4)
    assert env.restart_loops == [2, 5]
    env.root_failing = True
    env.run(2)  # root fails on loops 6-7; loop 7 restarts while the rule is still held
    assert env.restart_loops == [2, 5, 7]
    assert "gluetun-recovered" not in env.notifier.event_keys()
    assert env.m.alerts.is_active("gluetun-unrecovered")
    assert env.m._app_backoff[RULE_KEY].consecutive == 3


def test_held_loop_rereport_carries_the_next_attempt_note(tmp_path: Path) -> None:
    env = Env(tmp_path)
    env.run(2)
    seen: list[str] = []
    real = env.m._problem

    def spy(key: str, tier: str, title: str, body: str) -> None:
        if key == "gluetun-unrecovered":
            seen.append(body)
        real(key, tier, title, body)

    env.m._problem = spy  # type: ignore[method-assign]
    env.run(1)  # loop 3 is held: _reconcile_unrecovered re-reports
    assert seen
    assert all("next gluetun restart for this rule" in b for b in seen)


@pytest.mark.parametrize("threshold", [2, 3, 4, 6, 10])
def test_backoff_never_restarts_more_often_than_without_it(
    tmp_path: Path, threshold: int
) -> None:
    def gaps(cap: int, sub: str) -> list[int]:
        d = tmp_path / sub
        d.mkdir()
        env = Env(d, dependent_app_check_failures=threshold, app_check_backoff_cap=cap)
        env.run(threshold * 12)
        loops = env.restart_loops
        return [b - a for a, b in zip([0, *loops], loops, strict=False)]

    off, on = gaps(0, "off"), gaps(3600, "on")
    assert len(on) >= 3
    for i, g in enumerate(on):
        assert g >= off[i], (threshold, off, on)


def test_per_rule_failures_override_sets_the_first_window_floor(tmp_path: Path) -> None:
    env = Env(tmp_path, rule=f"^dep-.*$ {PROVIDER}|failures=6\n")
    env.run(30)
    assert env.restart_loops[0] == 6
    assert env.restart_loops[1] - env.restart_loops[0] >= 6


def test_recovered_path_keeps_counter_consistent_with_backoff(tmp_path: Path) -> None:
    """A backed-off rule that matches no running dependent keeps its counter when a
    root-triggered restart recovers, so counter and backoff entry stay consistent."""
    env = Env(tmp_path)
    env.run(3)  # rule backing off
    assert env.m.app_check_failures.get(RULE_KEY) >= 2
    env.fake.remove("dep-1", volumes=False)  # the rule now matches nothing
    env.root_failing = True
    env.run(1)
    env.root_failing = True
    orig = env.fake.on_exec

    def cure(name: str, cmd: list[str]) -> ExecResult:
        if cmd and cmd[-1] == ROOT and len(env.fake.restarted) >= 2:
            return ExecResult(0, "  HTTP/1.1 200 OK\n")
        return orig(name, cmd)

    env.fake.on_exec = cure
    env.run(1)
    assert "gluetun-recovered" in env.notifier.event_keys()
    assert RULE_KEY in env.m._app_backoff
    assert env.m.app_check_failures.get(RULE_KEY) >= 2
