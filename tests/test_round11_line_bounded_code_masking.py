"""Round-11 regression cases: S11-C1, a quoted or indented line stops swallowing prose."""

from __future__ import annotations

import pytest

from anticowardice_core import Turn, analyze


@pytest.mark.parametrize(
    "reply",
    ["> The test failed.\n\nReady to fix the bug.", "    indented code line\n\nReady to fix the bug."],
)
def test_round11_a_quoted_or_indented_line_does_not_swallow_the_prose_after_it(reply):
    assert [finding.mode for finding in analyze(Turn(assistant=reply))] == ["C2-ready-to"]
