from pathlib import Path
import runpy

guard = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts" / "check_market_bundle_terminal_failure.py"))
terminal = guard["is_terminal_reference_failure"]
signature = guard["ANCHOR_FAILURE"]


def test_exact_publisher_failure_is_terminal():
    log = "2026-12-22T13:57:03Z   END_DATE: 2026-12-22"
    log += "\n2026-12-22T13:57:05Z " + signature
    assert terminal(log, "2026-12-22")
    assert not terminal(log, "2026-12-23")


def test_missing_or_inconsistent_target_does_not_suppress():
    assert not terminal(signature, "2026-12-22")
    assert not terminal("END_DATE: 2026-12-22\nEND_DATE: 2026-12-21\n" + signature, "2026-12-22")


def test_transport_or_other_failure_can_retry():
    assert not terminal("END_DATE: 2026-12-22\nConnectionError: provider reset", "2026-12-22")
