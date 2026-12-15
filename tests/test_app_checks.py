"""app-checks.conf parsing (ADR-0018).

Why: the file format is the front door for this feature, and its one real risk
is the whitespace/regex split — a regex containing '|' alternation must never
collide with sites.conf's own '|' option separator (that's the whole reason this
isn't just another sites.conf role).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from gluetun_monitor.app_checks import load_rules, load_rules_report, parse_line


def test_parse_line_basic() -> None:
    rule, warnings = parse_line("^sonarr-.*$ https://provider.example/index.html")
    assert warnings == []
    assert rule is not None
    assert rule.pattern_str == "^sonarr-.*$"
    assert rule.pattern.search("sonarr-1") is not None
    assert rule.pattern.search("radarr-1") is None
    assert rule.spec.url == "https://provider.example/index.html"
    assert rule.spec.timeout is None
    assert rule.spec.tries is None
    assert rule.spec.failures is None


def test_parse_line_alternation_regex_survives_the_split() -> None:
    """A '|' inside the regex (alternation) must not be mistaken for sites.conf's
    '|key=value' separator — it's collision-free because the split is on
    whitespace, not '|', and container names never contain whitespace."""
    rule, warnings = parse_line("^(radarr|lidarr)$ https://provider.example/x|timeout=15")
    assert warnings == []
    assert rule is not None
    assert rule.pattern_str == "^(radarr|lidarr)$"
    assert rule.pattern.search("radarr") is not None
    assert rule.pattern.search("lidarr") is not None
    assert rule.pattern.search("sonarr") is None
    assert rule.spec.url == "https://provider.example/x"
    assert rule.spec.timeout == 15


def test_parse_line_failures_option() -> None:
    rule, warnings = parse_line("^x$ https://provider.example|failures=5")
    assert warnings == []
    assert rule is not None
    assert rule.spec.failures == 5


def test_parse_line_failures_option_capped() -> None:
    rule, warnings = parse_line("^x$ https://provider.example|failures=999")
    assert rule is not None
    assert rule.spec.failures is None  # over the cap -> ignored, not clamped
    assert any("exceeds the maximum" in w for w in warnings)


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "   ",
    ],
)
def test_parse_line_blank(raw: str) -> None:
    assert parse_line(raw) == (None, [])


def test_parse_line_missing_url_is_rejected() -> None:
    rule, warnings = parse_line("^sonarr-.*$")
    assert rule is None
    assert warnings and "malformed" in warnings[0]


def test_parse_line_empty_url_is_rejected() -> None:
    """A regex followed by only options (no URL before the '|') has nothing to
    probe -- rest.split('|')[0] trims to empty, which parse_entry reports as
    no SiteSpec at all, not merely an unsafe one."""
    rule, warnings = parse_line("^x$ |timeout=5")
    assert rule is None
    assert warnings and "has no URL" in warnings[0]


def test_parse_line_invalid_regex_is_rejected() -> None:
    rule, warnings = parse_line("^sonarr-(unclosed https://provider.example")
    assert rule is None
    assert warnings and "invalid container regex" in warnings[0]


def test_parse_line_unsafe_url_is_rejected() -> None:
    """The same wget '--' guard / URL-safety checks sites.conf applies (Tenet 1) —
    a leading-dash URL could be parsed as a wget flag."""
    rule, warnings = parse_line("^x$ --directory-prefix=/etc")
    assert rule is None
    assert warnings and "Ignoring app-check rule" in warnings[0]


def test_parse_line_role_option_warns_and_is_ignored() -> None:
    """role= parses (it's the shared sites.conf grammar) but has no effect on an
    app-check rule -- an app-check rule always gates a restart by construction."""
    rule, warnings = parse_line("^x$ https://provider.example|role=advisory")
    assert rule is not None
    assert rule.spec.role == "advisory"  # parsed, but check_dependent_app never reads it
    assert any("has no effect on app-check rules" in w for w in warnings)


def test_load_rules_report_skips_blanks_and_comments(tmp_path: Path) -> None:
    conf = tmp_path / "app-checks.conf"
    conf.write_text(
        "# a comment\n"
        "\n"
        "   \n"
        "^sonarr-.*$   https://a.example\n"
        "  # indented comment\n"
        "^(radarr|lidarr)$    https://b.example|timeout=15\n"
    )
    rules, rejected = load_rules_report(conf)
    assert rejected == []
    assert [r.pattern_str for r in rules] == ["^sonarr-.*$", "^(radarr|lidarr)$"]


def test_load_rules_report_missing_file_is_not_an_error(tmp_path: Path) -> None:
    """Off by default: a missing APP_CHECKS_FILE contributes nothing, mirroring
    sites.load_specs_report's treatment of a missing sites.conf."""
    rules, rejected = load_rules_report(tmp_path / "does-not-exist.conf")
    assert rules == []
    assert rejected == []


def test_load_rules_report_duplicate_rule_is_rejected(tmp_path: Path) -> None:
    conf = tmp_path / "app-checks.conf"
    conf.write_text(
        "^x$ https://a.example\n"
        "^x$ https://a.example\n"
    )
    rules, rejected = load_rules_report(conf)
    assert len(rules) == 1
    assert any("duplicate rule" in reason for _entry, reason in rejected)


def test_load_rules_drops_warnings(tmp_path: Path) -> None:
    conf = tmp_path / "app-checks.conf"
    conf.write_text("^x$ https://a.example\n")
    assert [r.pattern_str for r in load_rules(conf)] == ["^x$"]


def test_load_rules_report_bad_line_does_not_block_good_ones(tmp_path: Path) -> None:
    conf = tmp_path / "app-checks.conf"
    conf.write_text(
        "^sonarr-.*$ https://a.example\n"
        "not-a-valid-line-no-url\n"
        "^radarr-.*$ https://b.example\n"
    )
    rules, rejected = load_rules_report(conf)
    assert [r.pattern_str for r in rules] == ["^sonarr-.*$", "^radarr-.*$"]
    assert len(rejected) == 1


# ----- |match= response-body option (ADR-0018 amendment) -----

QB_MATCH = r'"connection_status":"connected"'


def test_parse_line_match_option() -> None:
    rule, warnings = parse_line(f"^qbittorrent$ http://localhost:8080/api/v2/transfer/info|match={QB_MATCH}")
    assert warnings == []
    assert rule is not None
    assert rule.spec.url == "http://localhost:8080/api/v2/transfer/info"
    assert rule.match_str == QB_MATCH
    assert rule.match is not None
    assert rule.match.search('{"connection_status":"connected","dht_nodes":3}') is not None
    assert rule.match.search('{"connection_status":"firewalled"}') is None


def test_parse_line_without_match_is_unchanged() -> None:
    rule, _ = parse_line("^x$ https://provider.example|timeout=5")
    assert rule is not None
    assert rule.match is None
    assert rule.match_str is None
    assert rule.key == "^x$ -> https://provider.example"  # byte-identical to pre-match keys


def test_parse_line_match_consumes_rest_of_line_including_pipes() -> None:
    """A body regex may use '|' alternation, so match= takes everything after it —
    other options must come BEFORE it."""
    rule, warnings = parse_line("^x$ https://p.example|timeout=9|failures=3|match=(ok|ready) now")
    assert warnings == []
    assert rule is not None
    assert rule.spec.timeout == 9
    assert rule.spec.failures == 3
    assert rule.match_str == "(ok|ready) now"


@pytest.mark.parametrize("opt", ["|match=", "|match=   ", "|match=(unclosed"])
def test_parse_line_bad_match_rejects_the_rule(opt: str) -> None:
    rule, warnings = parse_line(f"^x$ https://p.example{opt}")
    assert rule is None
    assert warnings and "match" in warnings[0]


def test_match_changes_the_rule_key() -> None:
    a, _ = parse_line("^x$ https://p.example|match=a")
    b, _ = parse_line("^x$ https://p.example|match=b")
    plain, _ = parse_line("^x$ https://p.example")
    assert a is not None and b is not None and plain is not None
    assert len({a.key, b.key, plain.key}) == 3


def test_load_rules_report_bad_match_is_reported(tmp_path: Path) -> None:
    conf = tmp_path / "app-checks.conf"
    conf.write_text("^x$ https://p.example|match=(oops\n^y$ https://q.example|match=ok  # note\n")
    rules, rejected = load_rules_report(conf)
    assert [r.pattern_str for r in rules] == ["^y$"]
    assert rules[0].match_str == "ok"
    assert len(rejected) == 1 and "match" in rejected[0][1]


# ----- match= hardening -----


def test_parse_line_match_that_matches_empty_string_is_rejected() -> None:
    """A regex matching "" passes on any body (even a failed fetch), so the rule
    could never fail: reject it loudly rather than fake-green."""
    for rx in (".*", "a*", "(x|)", "^"):
        rule, warnings = parse_line(f"^x$ https://p.example|match={rx}")
        assert rule is None, rx
        assert warnings and "matches the empty string" in warnings[0]


@pytest.mark.parametrize("opt", ["timeout=5", "tries=2", "failures=3", "role=advisory"])
def test_parse_line_option_after_match_is_rejected(opt: str) -> None:
    rule, warnings = parse_line(f"^x$ https://p.example|match=connected|{opt}")
    assert rule is None
    assert warnings and "must be the last option" in warnings[0]


def test_parse_line_alternation_in_match_is_still_fine() -> None:
    rule, warnings = parse_line("^x$ https://p.example|match=(a|timeoutx)")
    assert warnings == []
    assert rule is not None


# ----- bounded body search (ReDoS guard) -----

import time  # noqa: E402

from gluetun_monitor.app_checks import search_body  # noqa: E402


def test_search_body_match_and_no_match() -> None:
    assert search_body(r'"connection_status":"connected"', '{"connection_status":"connected"}') is True
    assert search_body(r'"connection_status":"connected"', '{"connection_status":"firewalled"}') is False
    assert search_body("(ok|ready)", "all ready") is True
    assert search_body("x", "") is False


def test_search_body_pattern_and_body_are_data_not_code() -> None:
    """Quotes, newlines and shell/Python metacharacters in either side are inert."""
    nasty = "'\"\n\\); import os; os._exit(3) #"
    assert search_body(r"\)", nasty) is True
    assert search_body("zzz", nasty) is False


def test_search_body_catastrophic_pattern_times_out_quickly() -> None:
    body = "a" * 65536 + "!"
    start = time.monotonic()
    assert search_body("(a+)+$", body) is None  # None = could not evaluate (timeout)
    assert time.monotonic() - start < 6
