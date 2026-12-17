"""The doubling-with-cap backoff arithmetic shared by every bounded backoff.

Pure and stateless so the wedge remediation backoff (ADR-0016) and the app-check
restart backoff (ADR-0018) double and clamp identically. Callers own the state.
"""

from __future__ import annotations


def next_backoff_loops(prev: int, cap_seconds: int, check_interval: int) -> int:
    """Next hold window, in loops, after a failed attempt.

    ``prev`` is the current window (0 before the first). Doubles from a floor of
    2, clamped to ``cap_seconds`` expressed in loops. ``cap_seconds == 0`` means
    backoff is disabled and returns 0; a positive cap smaller than one interval
    still throttles at 1 loop rather than silently reading as disabled.
    """
    cap_loops = cap_seconds // max(1, check_interval)
    if cap_seconds > 0:
        cap_loops = max(1, cap_loops)
    return min(max(2, prev * 2), cap_loops) if cap_loops > 0 else 0
