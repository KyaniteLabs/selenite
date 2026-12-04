"""Round-11 regression cases: S11-D1, a multiline quoted credential loses both halves."""

from __future__ import annotations

from conftest import ledger


def test_round11_a_flow_mapping_multiline_credential_loses_both_halves():
    secret = "S7nth3t1c_S3cr3t"
    redacted = ledger.redact('{"password": "first\n%s"}' % secret)

    assert secret not in redacted
    assert "first" not in redacted
