# ADR-0018: Per-dependent app-level (HTTP status) checks gate a restart

- **Status:** Proposed
- **Date:** 2026-09-15
- **Relates to:** ADR-0001 (test from inside the namespace), ADR-0003 (ordered
  gated recovery), ADR-0006 (per-dependent viability testing), ADR-0015
  (per-site role)

## Context

ADR-0001's root test and ADR-0006's per-dependent viability pool both answer
"does the tunnel work" — DNS resolves, a TCP/TLS handshake completes, a server
answers. Tenet 3 deliberately treats *any* HTTP response, even 401/403/5xx, as
a pass: the point of those tests is to distinguish "the VPN path is down" from
"a test site is unhappy," and a broken tunnel is not a sad website.

That leaves a real gap uncovered: a VPN provider whose *specific exit
endpoint* is L7-blocked by a destination site. The tunnel is up, DNS is fine,
TCP/TLS complete, the site answers — and answers with a 403, because it
fingerprinted the exit IP, not because anything is broken. ADR-0001/0006's
tests correctly call this healthy; it isn't, for the one thing that matters to
a dependent that needs that specific site. The one action that plausibly
fixes it is unrelated to anything ADR-0003/0004 already does: not restarting
or recreating the *dependent* (its container is fine), but restarting
*gluetun* in the hope of landing on a different exit endpoint.

This needs a check that is deliberately narrower than Tenet 3's "any response
is a pass": for this specific purpose, a 4xx/5xx response is the failure
signal, not proof of a working path. It is not a replacement for the root
test or the viability pool — it is a third, additional signal, scoped to
whichever dependents and sites actually need it, since most dependents don't
talk to an L7-fingerprinting endpoint at all and shouldn't pay for or gate on
this check.

A single global URL is not sufficient: different dependents talk to different
providers, so the natural shape is *N independent rules*, each pairing a set
of dependents (matched by name) with a URL to check from inside each of them.

## Decision

**New config surface, not a `SiteSpec` role.** `sites.conf`'s `|key=value`
suffix (ADR-0015) is tempting to reuse, but a container-name selector needs to
be a regex, and a regex legitimately contains `|` (alternation) — colliding
with the very character `sites.conf` uses as its field separator. Reusing that
grammar would silently break exactly the regexes operators would want to
write (`^(radarr|lidarr)$`). This is also conceptually a different kind of
check — sites.conf drives what's probed *from gluetun*; this drives what's
probed *from specific dependents* — so a separate file keeps both grammars
simple instead of overloading one into two purposes.

**`APP_CHECKS_FILE`** (default `/config/app-checks.conf`, live-reloaded each
loop like `sites.conf`), one rule per line:

```
# <container-name-regex><whitespace><url>[|timeout=N|tries=N|failures=N]
^sonarr-.*$          https://provider-a.example/index.html
^(radarr|lidarr)$    https://provider-b.example/index.html|timeout=15|failures=5
```

Each line splits on the *first* run of whitespace. This is collision-free
because Docker container names are restricted to `[a-zA-Z0-9][a-zA-Z0-9_.-]+`
— no valid name-matching regex ever needs to match a literal space, so
whitespace is a separator a regex field can never legitimately contain. The
remainder after the split is `sites.conf`'s existing `url[|timeout=N|tries=N]`
grammar, parsed by the same `sites.parse_entry()`, extended with one new
option key (`failures`, below) alongside the existing `timeout`/`tries` —
same forgiving-and-loud validation, same unsafe-URL rejection (`sites.
unsafe_site_reason()`), same per-option sanity caps (`_OPTION_CAPS`). A
`role=` option parses but is meaningless here (an app-check rule always gates
a restart by construction) and is warned-and-ignored, not silently accepted —
consistent with every other unrecognized-but-parseable option in that parser.

**The probe itself is unchanged.** `connectivity.probe_site()` already execs
`wget --spider -S` inside a container and parses the final HTTP status
(following redirects — GNU and busybox wget both do, by default) into
`SiteResult.http_code`. No new exec path, no new wget invocation. Only the
pass/fail *interpretation* is new and specific to this check:

```
pass  iff  http_code != "N/A" and int(http_code) < 400
```

This is a deliberate, scoped narrowing of Tenet 3's "any response is a pass"
— not a contradiction of it. Tenet 3 governs the root/viability tests, whose
job is "does the path work at all." This check's job is "is this specific
site blocking this specific exit," a strictly narrower question that a 403
answers directly. `exec_failed` (the probe never ran — no EXEC permission,
container gone, no wget) is excluded from both, unchanged: it is never
evidence of a site block, only of a fault on the monitor's own exec path
(#137, Tenets 1 and 7).

**Each rule runs serially against its matched dependents, short-circuiting on
first failure.** For a rule, the question is "can *any* matched container not
reach this site" — once one has failed, the rest add no information, and
running serially (rather than the `MAX_PARALLEL_CHECKS`-bounded fan-out
ADR-0006 uses for the viability pool) naturally avoids hammering an
already-blocking endpoint from every matched container in the same loop.

**Each rule gets its own independent consecutive-failure counter**, keyed by
its own identity (`"<pattern> -> <url>"`) in a `state.Counter` — the same
per-key counter class `site_failures` already uses, reused as-is (no new
counter type). A rule with zero currently-matched dependents is neither a
pass nor a failure this loop — nothing to test — and does not touch its
counter, mirroring how the root test's `unprobeable` state never touches
`site_failures` either.

**`DEPENDENT_APP_CHECK_FAILURES`** (default `= FAIL_THRESHOLD`) is the
consecutive-loop threshold before a rule's failure gates a restart — the same
"over-observe, under-react" posture (Tenet 8) as every other restart trigger
in this codebase, so a single L7 blip doesn't roll the tunnel any more
readily than a single flaky root-test site does. It is a **global default**,
overridable **per rule** via `|failures=N` on that rule's line — the same
option-grammar extension `|timeout=`/`|tries=` already use, capped the same
way (`_OPTION_CAPS`) so an absurd per-rule value can't silently create a
restart that never fires or fires on a single blip. A flakier provider can
tolerate more consecutive misses than a stricter one without a global
setting forcing one number on every rule.

**A breached rule feeds the existing restart path, not a new one.** A rule
that crosses its threshold is folded into the same `breached` list
`check_gluetun_sites()` already produces (as an attribution string,
`app-check[<pattern>] (<container>: <detail>)`), so it flows through the
single existing restart-and-reverify machinery in `monitor.py`'s main loop
unchanged: one attribution log line, one notification body, one
`_unrecovered_sites` hold on failure. The hold is keyed on stable ids (root
site URLs and `AppCheckRule.key`), not on the attribution string, and stays
until each rule's failure counter has genuinely cleared, so a still-failing
rule never produces a false "resolved" on `gluetun-unrecovered`. No second
restart path to keep in sync with the first.

**Post-restart re-verification includes the triggering app-check rule(s).**
ADR-0003's re-verify-before-declaring-recovered discipline exists precisely
so a restart is never reported as having fixed something it didn't actually
fix (Tenet 7 — never fake-green). A restart triggered by an app-check failure
must re-run *that* check after the restart, not just gluetun's root site set:
confirming the root sites still pass says nothing about whether the new exit
endpoint actually cleared the L7 block that caused the restart in the first
place. Declaring "recovered" without that confirmation would be exactly the
fake-green this monitor exists to avoid.

**A rule matching zero dependents for an extended stretch is a probable
misconfiguration, not silence.** Mirroring the existing `_warned_missing`
treatment of a `DEPENDENT_CONTAINERS` entry that never resolves to a running
container, a rule whose regex matches nothing for
`_UNPROBEABLE_ALERT_LOOPS` (5) consecutive loops gets one deduped `WARN` —
otherwise a typo'd regex just quietly checks nothing, forever, with no
signal that it isn't doing its job.

## Consequences

Operators get a way to say "this specific site, through this specific set of
containers, is worth restarting the tunnel over" without that site's 403
being silently absorbed as "healthy" by the root test's Tenet-3 tolerance,
and without hand-rolling a sidecar script. The mechanism is additive and
off by default (an absent or empty `APP_CHECKS_FILE` is a no-op) — nothing
about the existing root test or viability pool changes.

The cost is a second small config-file grammar to document and reason about
alongside `sites.conf`, and a second thing (beyond the root site set) that
post-restart re-verification must cover — a small, bounded addition to
`_run_once_body`, not a parallel state machine.

This intentionally does not attempt to make the check free-form (an arbitrary
operator-supplied command). Dependents in this stack are a heterogeneous mix
of images (busybox wget on Alpine/linuxserver bases vs. others), and a single
free-form command applied across every regex-matched container inherits that
heterogeneity — it would need to work identically in every shell/toolset the
regex happens to match. `wget --spider -S` is already proven to work
consistently across the busybox/GNU divide (`connectivity.py`); standardizing
on URL + status code keeps that guarantee. A free-form command, if ever
needed, is a distinct follow-up with its own ADR, not an extension of this
one.

Deliberately deferred: folding app-check results into the persistent
per-site stats/advisory layer (ADR-0008) the way root-test sites already
are, since app-checks aren't `SiteSpec`s and don't currently flow through
`SiteStatsStore`.

## Amendment: optional response-body match

The status-only check leaves one gap: a dependent whose own service is dead
while the tunnel, DNS and the destination site all answer. The motivating case
is a torrent client whose forwarded port silently stops working: its
transfer-info endpoint returns HTTP 200 throughout, but reports
`"connection_status":"firewalled"` instead of `"connected"`, and nothing
transfers. Gluetun-side signals cannot see it. Restarting gluetun (a fresh
handshake and port-forward negotiation) is the fix, so it belongs in this
check rather than a new mechanism.

A rule may carry an optional trailing `|match=<regex>`:

```
^qbittorrent$   http://localhost:8080/api/v2/transfer/info|match="connection_status":"connected"
```

The pass condition becomes `http_code < 400` **and** the regex is found
(`re.search`) in the response body. Everything else is unchanged: the same
status probe runs first, the same serial/short-circuit evaluation, the same
per-rule consecutive-failure counter and `|failures=`, the same restart path
and the same post-restart re-verification of the triggering rule. A rule with
no `match=` behaves, and is keyed, exactly as before.

Decisions within the amendment:

- **`match=` takes the rest of the line.** A body regex wants `|` alternation as
  much as the container regex does, so it cannot share the `|`-delimited option
  grammar. It is split off before `sites.parse_entry()` and must be the last
  option. An empty or invalid regex rejects the whole rule, like a bad
  container regex. So does a regex that matches the empty string (it could
  never fail, and would turn a failed fetch into a pass), and one whose tail
  looks like another option (`|timeout=`, `|tries=`, `|failures=`, `|role=`),
  which would otherwise be silently swallowed into the regex.
- **The body is bounded.** At most 64 KiB (`MAX_BODY_BYTES`) is read, capped
  inside the container with `head -c` so an oversized or endless response never
  crosses the exec transport, and only that much is searched.
- **The search is time-bounded too.** Capping the body does not make an
  operator-supplied regex safe: Python's `re` has no timeout and a
  catastrophic pattern such as `(a+)+$` can run for minutes on 64 KiB, stalling
  the monitor loop. The search therefore runs in a short-lived stdlib
  subprocess (`python -I`, pattern and body passed as JSON on stdin, never
  interpolated into code or a shell) that is killed after
  `MATCH_TIMEOUT_SECONDS` (2s). No new dependency. A timeout, like a body fetch
  that cannot run, says nothing about the site: the container is skipped and
  not counted, with one warning per rule.
- **Second request, status first.** `probe_site()` is untouched; the body is
  fetched by a separate `wget -O -` (via `sh -c`, URL passed as a positional
  argument, never interpolated) only after the status check passed, so a 403
  still reports as a 403. The cost is a second request per check and a
  dependency on `sh` and `head` in the matched container, which busybox and
  GNU images both ship. If the fetch cannot run (exec failure, no `sh`/`head`)
  the container is skipped and not counted, the same treatment as an exec
  failure on the status probe (#137, Tenets 1 and 7). A body that can be
  fetched but is empty or does not match is a real failure.
- **A settle window after a restart.** A service behind a body-match rule
  usually recovers a little after the tunnel does (a torrent client has to
  renegotiate its forwarded port), so judging it on the first look would report
  a fix that works as "still failing". During post-restart re-verification only,
  a failing rule that has `match=` is retried once per `CHECK_INTERVAL` for up
  to `APP_CHECK_SETTLE_SECONDS` (default 180, `0` disables) before the failure
  stands. Rules without `match=`, and the normal per-loop evaluation, are
  unchanged. A failure detail says whether the body was empty or how many bytes
  it held, so a failed fetch reads differently from a real mismatch.
- **The rule key includes the regex** when one is set, so changing `match=` on
  a live-reloaded rule starts a clean streak, and two rules differing only in
  `match=` are distinct. Rules without it keep their old key.
- **Still no command execution.** An operator-supplied script was considered
  and rejected for this check: it widens the permission surface of the monitor
  considerably and inherits the heterogeneity problem described above. A
  regex over a bounded response body covers the status-endpoint case without
  either.
- **Prerequisite for the qBittorrent example.** The WebUI setting "Bypass
  authentication for clients on localhost" must be enabled; otherwise the API
  answers 403 and the rule fails on status before the body is read.

## Amendment: a persistent breach backs off its own restart trigger

A breach that a restart cannot cure (a `match=` rule on a provider with no
port forwarding, a block that follows the account rather than the exit) kept
the rule above its threshold, so gluetun and every dependent were restarted
every `threshold` loops with no cooldown, roughly 11 to 40 restarts an hour.
The settle window only delays the re-verify; it never limited how often a
restart could be triggered. ADR-0016's backoff did not apply either: it
throttles dependent remediation, not the gluetun restart.

- **Per-rule doubling backoff on the restart trigger.** A gluetun restart
  whose re-verify still shows a rule failing increments that rule's count, and
  the rule is then **held** for a window that doubles with each such restart,
  using ADR-0016's formula (`min(max(2, prev*2), cap_loops)`, a positive cap
  below one interval floors to 1 loop). The first window is never shorter than
  the rule's own threshold (`|failures=` or the global default, at least 2)
  and later windows double from there, so the backoff can never restart
  gluetun more often than `APP_CHECK_BACKOFF_CAP=0` does. While the window is
  open, the rule crossing its threshold is logged and left out of the breach
  list; its failure counter keeps counting, so a rule that is still failing
  restarts gluetun in the first loop after the window closes. State is a small
  in-memory dict keyed by the rule key (`pattern -> url`, plus `match=` when
  set), never persisted.
- **It gates the trigger, never the verification.** Probes run every loop, the
  dependent phase runs on held loops, and the post-restart re-verify
  (including its settle window) evaluates every rule, held ones included.
  "Recovered" is still only reported once the triggering rule passes (Tenet
  7), and `gluetun-unrecovered` stays active for as long as the rule fails;
  its body names the next attempt.
- **A root-site breach always restarts**, whatever any rule's backoff says. If
  that restart's re-verify still shows a held rule failing, the rule's window
  grows as it would after a rule-triggered restart.
- **No signature reset** (unlike ADR-0016): a rule still failing after a
  restart is itself the signature. The state drops when the rule passes a
  probe (logged at INFO) or is removed from the file.
- **Applies to every rule**, with or without `match=`. `APP_CHECK_BACKOFF_CAP`
  is the ceiling in seconds (default 3600); `0` disables it and restores the
  previous every-`threshold`-loops cadence exactly.
- **Restarting the monitor is the reset lever.** The state is not persisted,
  so a new process may restart gluetun once immediately for a rule that was
  backing off; that one extra restart is accepted over persisting more state
  (Tenet 9). The backoff follows the rule key (regex, URL and `match=` when
  set), the same identity the failure counter uses, so editing any of them is
  a different rule and starts clean, while reordering unrelated lines keeps
  it.

- **Edges, by design.** A rule that passes inside every re-verify (the
  provider unblocks briefly after each restart) never backs off, because only
  a rule still failing after a restart is counted. A failed restart, or a
  re-verify that cannot probe, does not start a backoff either. A
  root-triggered restart that leaves a held rule failing also grows that
  rule's window. Backoff state for a rule that currently matches no running
  dependent persists, with its failure counter, until the rule passes or is
  removed.

This is the second bounded exception to Tenet 9, after ADR-0016: it backs off
a repeat that is known not to be helping, bounded by a cap and by an off
switch, and it leaves the cheap self-healing path alone.
