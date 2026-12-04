"""Round-11 regression cases: S11-B2, per-item ledger redaction."""

from __future__ import annotations

from conftest import ledger


def test_round11_an_unrelated_value_survives_a_secret_item():
    redacted = ledger.redact(
        '[{"name":"DB_PASSWORD","value":"sup3rs3cret"},{"name":"GREETING","value":"hello"}]'
    )

    assert "sup3rs3cret" not in redacted
    assert "hello" in redacted
