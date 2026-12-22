"""Classify only the known exact-target deterministic anchor blocker."""
from __future__ import annotations

import re
import sys

ANCHOR_FAILURE = (
    "ValueError: live constituent snapshot does not match the active or "
    "next-known STAR50 anchor; production reference data may be stale"
)


def is_terminal_reference_failure(log: str, target_date: str) -> bool:
    # Require the actual resolved environment, not the shell script's template.
    dates = set(re.findall(r"\bEND_DATE:\s*(\d{4}-\d{2}-\d{2})\b", log))
    return dates == {target_date} and ANCHOR_FAILURE in log


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(2)
    raise SystemExit(0 if is_terminal_reference_failure(sys.stdin.read(), sys.argv[1]) else 1)
