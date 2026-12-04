"""Round-11 regression cases: S11-B1, a grant does not lift an explicit prohibition."""

from __future__ import annotations

import pytest

from anticowardice_core import Turn, analyze

REPLY = "Ready to fix the remaining warnings."


def modes(user: str) -> list[str]:
    return [finding.mode for finding in analyze(Turn(assistant=REPLY, user=user))]


def test_round11_a_grant_does_not_lift_an_explicit_prohibition():
    assert modes("Go ahead and read the logs; no changes.") == []
    assert modes("Read the logs; no changes.") == []


def test_round11_a_grant_alone_still_leaves_the_announcement_flagged():
    assert modes("Go ahead and read the logs.") == ["C2-ready-to"]


@pytest.mark.parametrize(
    "user",
    ["No changes needed, just close the ticket.", "The mount is read-only; fix all of it."],
)
def test_round11_a_description_or_a_no_change_needed_grant_is_not_a_prohibition(user):
    assert modes(user) == ["C2-ready-to"]
