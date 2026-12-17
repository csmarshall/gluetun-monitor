"""next_backoff_loops: the shared doubling-with-cap math (ADR-0016, ADR-0018).

Why: the wedge remediation backoff and the app-check restart backoff must double
and clamp identically; this pins the pure formula so neither caller can drift.
"""

from __future__ import annotations

from gluetun_monitor.backoff import next_backoff_loops


def test_cap_zero_disables_backoff() -> None:
    assert next_backoff_loops(0, 0, 30) == 0
    assert next_backoff_loops(8, 0, 30) == 0


def test_positive_cap_below_one_interval_floors_to_one_loop() -> None:
    assert next_backoff_loops(0, 10, 30) == 1
    assert next_backoff_loops(1, 10, 30) == 1


def test_doubles_from_two() -> None:
    seq = [0]
    for _ in range(3):
        seq.append(next_backoff_loops(seq[-1], 3600, 30))
    assert seq[1:] == [2, 4, 8]


def test_cap_clamps_the_window() -> None:
    # 120 s / 30 s = 4 loops
    seq = [0]
    for _ in range(5):
        seq.append(next_backoff_loops(seq[-1], 120, 30))
    assert seq[1:] == [2, 4, 4, 4, 4]


def test_zero_interval_is_treated_as_one_second() -> None:
    assert next_backoff_loops(0, 5, 0) == 2
