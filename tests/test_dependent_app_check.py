"""Monitor.check_dependent_app + its wiring into the restart/reverify path (ADR-0018).

Why: this is the actual decision logic (threshold gating, short-circuit-on-first-
failure, the zero-match warning, and — the whole point of the ADR — that a breach
here restarts gluetun and gets re-verified the same as a root-site breach, without
polluting the per-site stats sidecar with a non-SiteSpec attribution string).
"""

from __future__ import annotations

import io
import random
from pathlib import Path

import pytest

from gluetun_monitor.config import Config
from gluetun_monitor.docker_client import ExecResult
from gluetun_monitor.logging_setup import Logger
from gluetun_monitor.monitor import _UNPROBEABLE_ALERT_LOOPS, Monitor

from .fakes import FakeDockerClient, FakeNotifier

GLUETUN_ID = "a" * 64


@pytest.fixture
def sites_file(tmp_path: Path) -> str:
    conf = tmp_path / "sites.conf"
    conf.write_text("https://www.google.com\n")
    return str(conf)


def _app_checks_file(tmp_path: Path, contents: str) -> str:
    conf = tmp_path / "app-checks.conf"
    conf.write_text(contents)
    return str(conf)


def _monitor(
    fake: FakeDockerClient, sites_file: str, *, notifier: FakeNotifier | None = None, **cfg_overrides
) -> Monitor:
    cfg = Config(config_file=sites_file, gluetun_container="gluetun", **cfg_overrides)
    logger = Logger(log_file=None, level="DEBUG", stream=io.StringIO())
    return Monitor(
        fake, cfg, logger, rng=random.Random(0), sleep=lambda _s: None, notifier=notifier
    )


def _ok(name: str, cmd: list[str]) -> ExecResult:
    return ExecResult(0, "  HTTP/1.1 200 OK\n")


def _forbidden(name: str, cmd: list[str]) -> ExecResult:
    return ExecResult(8, "  HTTP/1.1 403 Forbidden\n")


# ----- check_dependent_app unit tests -----


def test_passing_check_is_not_breached(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")
    fake.on_exec = _ok
    m = _monitor(
        fake, sites_file,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
    )
    assert m.check_dependent_app(["dep-1"]) == []
    assert m.app_check_failures.get("^dep-.*$ -> https://provider.example") == 0


def test_failure_below_threshold_does_not_breach(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec = _forbidden
    m = _monitor(
        fake, sites_file,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
        dependent_app_check_failures=2,
    )
    assert m.check_dependent_app(["dep-1"]) == []  # 1st failure, threshold 2
    assert m.check_dependent_app(["dep-1"]) != []  # 2nd failure -> breach


def test_breach_attribution_names_container_and_status(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec = _forbidden
    m = _monitor(
        fake, sites_file,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
        dependent_app_check_failures=1,
    )
    breached = m.check_dependent_app(["dep-1"])
    assert len(breached) == 1
    assert "^dep-.*$" in breached[0]
    assert "dep-1" in breached[0]
    assert "403" in breached[0]


def test_per_rule_failures_override(tmp_path: Path, sites_file: str) -> None:
    """|failures=1 on the rule overrides DEPENDENT_APP_CHECK_FAILURES=5."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec = _forbidden
    m = _monitor(
        fake, sites_file,
        app_checks_file=_app_checks_file(
            tmp_path, "^dep-.*$ https://provider.example|failures=1\n"
        ),
        dependent_app_check_failures=5,
    )
    assert m.check_dependent_app(["dep-1"]) != []  # breaches on the very first failure


def test_exec_failed_is_skipped_not_counted(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)

    def handler(name: str, cmd: list[str]) -> ExecResult:
        raise RuntimeError("container gone")

    fake.on_exec = handler
    m = _monitor(
        fake, sites_file,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
        dependent_app_check_failures=1,
    )
    assert m.check_dependent_app(["dep-1"]) == []
    assert m.app_check_failures.get("^dep-.*$ -> https://provider.example") == 0


def test_short_circuits_on_first_failure(tmp_path: Path, sites_file: str) -> None:
    """A rule matching several containers stops at the first real failure —
    the rest are never probed (ADR-0018: 'can ANY matched container not reach
    this site' needs only one answer)."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    probed: list[str] = []

    def handler(name: str, cmd: list[str]) -> ExecResult:
        probed.append(name)
        return ExecResult(8, "  HTTP/1.1 403 Forbidden\n")

    fake.on_exec = handler
    m = _monitor(
        fake, sites_file,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
        dependent_app_check_failures=1,
    )
    breached = m.check_dependent_app(["dep-1", "dep-2", "dep-3"])
    assert breached != []
    assert probed == ["dep-1"]  # dep-2/dep-3 never probed


def test_zero_match_warns_once_after_streak(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec = _ok
    log_stream = io.StringIO()
    cfg = Config(
        config_file=sites_file, gluetun_container="gluetun",
        app_checks_file=_app_checks_file(tmp_path, "^no-such-container$ https://provider.example\n"),
    )
    m = Monitor(fake, cfg, Logger(log_file=None, level="DEBUG", stream=log_stream),
                rng=random.Random(0), sleep=lambda _s: None)
    for _ in range(_UNPROBEABLE_ALERT_LOOPS - 1):
        m.check_dependent_app([])
    assert "matched no running dependent" not in log_stream.getvalue()
    m.check_dependent_app([])
    assert "matched no running dependent" in log_stream.getvalue()


# ----- full run_once integration -----


def test_app_check_breach_restarts_gluetun_and_skips_stats(tmp_path: Path, sites_file: str) -> None:
    """A healthy root site set + a failing app-check rule still restarts gluetun
    (the whole point of ADR-0018), but the synthetic attribution string never
    reaches the per-site stats sidecar (deliberately deferred)."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd and cmd[-1] == "https://provider.example":
            return ExecResult(8, "  HTTP/1.1 403 Forbidden\n")
        return ExecResult(0, "")  # root sites + dependent viability all pass

    fake.on_exec = handler
    m = _monitor(
        fake, sites_file,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
        dependent_app_check_failures=1,
    )
    m.run_once()
    assert "gluetun" in fake.restarted
    assert not any("app-check" in key for key in m.stats.sites)


def test_reverify_after_restart_rechecks_app_check(tmp_path: Path, sites_file: str) -> None:
    """After the restart, the app-check must be re-run: it started failing, and
    stays failing post-restart here -> the monitor must report unrecovered, not
    a false 'recovered' (Tenet 7)."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")
    notifier = FakeNotifier()

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd and cmd[-1] == "https://provider.example":
            return ExecResult(8, "  HTTP/1.1 403 Forbidden\n")  # still blocked after restart
        return ExecResult(0, "")

    fake.on_exec = handler
    m = _monitor(
        fake, sites_file, notifier=notifier,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
        dependent_app_check_failures=1,
        apprise_urls=("json://example.test",),
    )
    m.run_once()
    assert "gluetun" in fake.restarted
    bodies = " ".join(e.body for e in notifier.events)
    assert "still failing" in bodies
    assert "app-check" in bodies


def test_reverify_recovers_when_app_check_now_passes(tmp_path: Path, sites_file: str) -> None:
    """The mirror case: the app-check triggered the restart, and after it the
    site is reachable again -> genuinely recovered, not held open forever."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")
    notifier = FakeNotifier()

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd and cmd[-1] == "https://provider.example":
            # Fails until gluetun has been restarted, then passes (new exit endpoint).
            if fake.restarted:
                return ExecResult(0, "  HTTP/1.1 200 OK\n")
            return ExecResult(8, "  HTTP/1.1 403 Forbidden\n")
        return ExecResult(0, "")

    fake.on_exec = handler
    m = _monitor(
        fake, sites_file, notifier=notifier,
        app_checks_file=_app_checks_file(tmp_path, "^dep-.*$ https://provider.example\n"),
        dependent_app_check_failures=1,
        apprise_urls=("json://example.test",),
    )
    m.run_once()
    assert "gluetun" in fake.restarted
    bodies = " ".join(e.body for e in notifier.events)
    assert "still failing" not in bodies
    assert any("healthy again" in e.body for e in notifier.events)


# ----- |match= response-body check (ADR-0018 amendment) -----

_BODY_URL = "http://localhost:8080/api/v2/transfer/info"
_BODY_RULE = f"^dep-.*$ {_BODY_URL}|match=\"connection_status\":\"connected\"\n"


def _body_handler(body: str, *, status: str = "  HTTP/1.1 200 OK\n", body_exit: int = 0):
    """wget --spider -S probe answers `status`; the body fetch (sh -c ... | head)
    answers `body`."""
    calls: list[list[str]] = []

    def handler(name: str, cmd: list[str]) -> ExecResult:
        calls.append(cmd)
        if cmd[0] == "sh":
            return ExecResult(body_exit, body)
        return ExecResult(0 if status.startswith("  HTTP/1.1 2") else 8, status)

    return handler, calls


def test_body_match_passes(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, _ = _body_handler('{"connection_status":"connected","dht_nodes":9}')
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=1)
    assert m.check_dependent_app(["dep-1"]) == []


def test_body_mismatch_is_a_real_failure(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, _ = _body_handler('{"connection_status":"firewalled"}')
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=2)
    assert m.check_dependent_app(["dep-1"]) == []  # below threshold
    breached = m.check_dependent_app(["dep-1"])
    assert len(breached) == 1
    assert "dep-1" in breached[0]
    assert "body did not match" in breached[0]


def test_http_error_short_circuits_before_body_fetch(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, calls = _body_handler(
        '{"connection_status":"connected"}', status="  HTTP/1.1 403 Forbidden\n"
    )
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=1)
    breached = m.check_dependent_app(["dep-1"])
    assert "403" in breached[0]
    assert all(c[0] != "sh" for c in calls)


def test_rule_without_match_never_fetches_a_body(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, calls = _body_handler("whatever")
    m = _monitor(fake, sites_file,
                 app_checks_file=_app_checks_file(tmp_path, f"^dep-.*$ {_BODY_URL}\n"))
    assert m.check_dependent_app(["dep-1"]) == []
    assert all(c[0] == "wget" for c in calls)


def test_body_fetch_is_bounded_and_url_is_an_argument(tmp_path: Path, sites_file: str) -> None:
    """The URL travels as a positional arg (never interpolated into the shell
    string) and the read is capped with head -c."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, calls = _body_handler('{"connection_status":"connected"}')
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE))
    m.check_dependent_app(["dep-1"])
    (sh_cmd,) = [c for c in calls if c[0] == "sh"]
    assert sh_cmd[1] == "-c"
    assert "head -c" in sh_cmd[2]
    assert _BODY_URL not in sh_cmd[2]
    assert _BODY_URL in sh_cmd


def test_body_beyond_cap_is_not_searched(tmp_path: Path, sites_file: str) -> None:
    from gluetun_monitor.app_checks import MAX_BODY_BYTES

    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, _ = _body_handler("x" * MAX_BODY_BYTES + '"connection_status":"connected"')
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=1)
    assert m.check_dependent_app(["dep-1"]) != []


def test_body_fetch_that_cannot_run_is_skipped_not_counted(tmp_path: Path, sites_file: str) -> None:
    """No sh/head in the image (exit 127) is a fault on our exec path, not a site block."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, _ = _body_handler("sh: head: not found", body_exit=127)
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=1)
    assert m.check_dependent_app(["dep-1"]) == []
    assert m.app_check_failures.get(m._app_check_rules[0].key) == 0


def test_body_fetch_exec_exception_is_skipped(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[0] == "sh":
            raise RuntimeError("container gone")
        return ExecResult(0, "  HTTP/1.1 200 OK\n")

    fake.on_exec = handler
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=1)
    assert m.check_dependent_app(["dep-1"]) == []


def test_body_mismatch_restarts_and_reverifies(tmp_path: Path, sites_file: str) -> None:
    """Mismatch before the restart, match after -> same restart/re-verify path,
    genuinely recovered."""
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")
    notifier = FakeNotifier()

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd[0] == "sh":
            if fake.restarted:
                return ExecResult(0, '{"connection_status":"connected"}')
            return ExecResult(0, '{"connection_status":"firewalled"}')
        if cmd[-1] == _BODY_URL:
            return ExecResult(0, "  HTTP/1.1 200 OK\n")
        return ExecResult(0, "")

    fake.on_exec = handler
    m = _monitor(
        fake, sites_file, notifier=notifier,
        app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
        dependent_app_check_failures=1,
        apprise_urls=("json://example.test",),
    )
    m.run_once()
    assert "gluetun" in fake.restarted
    assert "still failing" not in " ".join(e.body for e in notifier.events)


def test_empty_body_is_distinguished_from_mismatch(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, _ = _body_handler("")
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=1)
    breached = m.check_dependent_app(["dep-1"])
    assert "body was empty" in breached[0]


def test_mismatch_detail_reports_byte_count(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, _ = _body_handler("abcde")
    m = _monitor(fake, sites_file, app_checks_file=_app_checks_file(tmp_path, _BODY_RULE),
                 dependent_app_check_failures=1)
    assert "5 bytes" in m.check_dependent_app(["dep-1"])[0]


def _restart_handler(fake: FakeDockerClient, healthy_after_n_body_fetches: int | None):
    state = {"fetches_after_restart": 0}

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd[0] == "sh":
            if fake.restarted:
                state["fetches_after_restart"] += 1
                n = healthy_after_n_body_fetches
                if n is not None and state["fetches_after_restart"] >= n:
                    return ExecResult(0, '{"connection_status":"connected"}')
            return ExecResult(0, '{"connection_status":"firewalled"}')
        if cmd[-1] == _BODY_URL:
            return ExecResult(0, "  HTTP/1.1 200 OK\n")
        return ExecResult(0, "")

    return handler, state


def _settle_monitor(tmp_path: Path, sites_file: str, fake: FakeDockerClient, notifier: FakeNotifier,
                    sleeps: list[float], rule: str = _BODY_RULE) -> Monitor:
    cfg = Config(
        config_file=sites_file, gluetun_container="gluetun",
        app_checks_file=_app_checks_file(tmp_path, rule),
        dependent_app_check_failures=1, apprise_urls=("json://example.test",),
        check_interval=37, app_check_settle_seconds=148,
    )
    return Monitor(fake, cfg, Logger(log_file=None, level="DEBUG", stream=io.StringIO()),
                   rng=random.Random(0), sleep=sleeps.append, notifier=notifier)


def test_reverify_settle_window_retries_until_body_matches(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")
    fake.on_exec, state = _restart_handler(fake, healthy_after_n_body_fetches=3)
    notifier = FakeNotifier()
    sleeps: list[float] = []
    _settle_monitor(tmp_path, sites_file, fake, notifier, sleeps).run_once()
    assert state["fetches_after_restart"] == 3
    assert "still failing" not in " ".join(e.body for e in notifier.events)


def test_reverify_persistent_mismatch_is_still_failing_after_window(
    tmp_path: Path, sites_file: str
) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")
    fake.on_exec, state = _restart_handler(fake, healthy_after_n_body_fetches=None)
    notifier = FakeNotifier()
    sleeps: list[float] = []
    _settle_monitor(tmp_path, sites_file, fake, notifier, sleeps).run_once()
    assert state["fetches_after_restart"] == 1 + 148 // 37  # first look + one per interval
    assert sleeps.count(37) == 4
    assert "still failing" in " ".join(e.body for e in notifier.events)


def test_reverify_without_match_has_no_settle_window(tmp_path: Path, sites_file: str) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.add_container("dep-1", network_mode=f"container:{GLUETUN_ID}")

    def handler(name: str, cmd: list[str]) -> ExecResult:
        if cmd[:2] == ["ls", "/sys/class/net"]:
            return ExecResult(0, "eth0\nlo\n")
        if cmd[-1] == _BODY_URL:
            return ExecResult(8, "  HTTP/1.1 403 Forbidden\n")
        return ExecResult(0, "")

    fake.on_exec = handler
    notifier = FakeNotifier()
    sleeps: list[float] = []
    _settle_monitor(tmp_path, sites_file, fake, notifier, sleeps,
                    rule=f"^dep-.*$ {_BODY_URL}\n").run_once()
    assert 37 not in sleeps
    assert "still failing" in " ".join(e.body for e in notifier.events)


def test_search_timeout_is_skipped_not_counted_and_warned_once(
    tmp_path: Path, sites_file: str
) -> None:
    fake = FakeDockerClient()
    fake.add_container("gluetun", id=GLUETUN_ID)
    fake.on_exec, _ = _body_handler("a" * 100)
    log = io.StringIO()
    cfg = Config(
        config_file=sites_file, gluetun_container="gluetun", dependent_app_check_failures=1,
        app_checks_file=_app_checks_file(tmp_path, f"^dep-.*$ {_BODY_URL}|match=(a+)+$\n"),
    )
    m = Monitor(fake, cfg, Logger(log_file=None, level="DEBUG", stream=log),
                rng=random.Random(0), sleep=lambda _s: None)
    import gluetun_monitor.monitor as mon

    real = mon.search_body
    mon.search_body = lambda _p, _b: None  # type: ignore[assignment]
    try:
        assert m.check_dependent_app(["dep-1"]) == []
        assert m.check_dependent_app(["dep-1"]) == []
    finally:
        mon.search_body = real  # type: ignore[assignment]
    assert m.app_check_failures.get(m._app_check_rules[0].key) == 0
    assert log.getvalue().count("timed out") == 1  # warned once per rule
    assert "(a+)+$" in log.getvalue()
