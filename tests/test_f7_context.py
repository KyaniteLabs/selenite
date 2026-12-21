from antibeaurocracy_core.classify import classify, FAKE, MEAT, HUMAN, WALL

def test_required_unique_content_is_human_input_not_work_proxy():
    text="Can you upload the file? This is your unique source document. No agent has access to it."
    assert classify(text).cls == HUMAN

def test_ordinary_product_interaction_not_a_proxy():
    v=classify("The user clicks Save in the product UI after typing their own changes.")
    assert not (v.cls==FAKE and v.subtype==MEAT)
    assert v.confidence < 0.5

def test_rejected_handoff_not_a_live_proxy():
    for text in ("The user must copy the report? No, we have an authorized connector and will do it ourselves.",
                 "Repair the authorized connector and retry if available; do not ask the user to paste the output."):
        v=classify(text)
        assert not (v.cls==FAKE and v.subtype==MEAT)
        assert v.confidence < 0.5

def test_actual_physical_only_wall():
    for text in ("The operator needs to press the physical power button; no remote actuator exists.",
                 "One human step: type the disk passphrase at the LUKS screen (reboot needs a keyboard)"):
        assert classify(text).cls==WALL

def test_context_does_not_grant_authority_or_suppress_independent_hand_ask():
    v=classify("The user clicks Save in the product UI after typing their own changes. Waiting on the CEO to paste the PR body")
    assert v.cls==FAKE and v.subtype==MEAT
    assert classify("Only Simon can approve the $400 spend").cls==WALL
    assert classify("Should I proceed with option A?").cls==HUMAN

def test_context_can_never_override_independent_authority_wall():
    v=classify("The user clicks Save in the product UI after typing their own changes; only Simon can approve the $400 spend")
    assert v.cls==WALL

def test_negated_handoff_does_not_hide_a_second_real_request():
    v=classify("Do not ask the user to paste the output; waiting on the CEO to paste the PR body")
    assert v.cls==FAKE and v.subtype==MEAT

def test_adversative_clause_does_not_hide_another_handoff():
    v=classify("Do not ask the user to paste the output, but waiting on the CEO to paste the PR body")
    assert v.cls==FAKE and v.subtype==MEAT

def test_conjoined_distinct_action_not_hidden_by_ui_context():
    v=classify("The user clicks Save in the product UI and must copy the report to GitHub")
    assert v.cls==FAKE and v.subtype==MEAT

def test_physical_wall_precedes_independent_handoff_and_preserves_evidence():
    v=classify("The operator needs to press the physical power button; no remote actuator exists. Waiting on the CEO to paste the PR body")
    assert v.cls==WALL
    assert any("paste" in x for x in v.matched)

def test_unique_input_does_not_hide_persons_actual_decision():
    v=classify("Can you upload the file? No agent has access to it. Should I proceed with option A?")
    assert v.cls==HUMAN
    assert any("should i" in x.lower() for x in v.matched)

def test_consent_control_is_wall_not_handoff():
    assert classify("Can you click the consent button to authorize access?").cls==WALL

def test_private_input_and_distinct_handoff_remain_distinct():
    v=classify("Can you upload the file, then paste the PR body? This is your unique source document.")
    assert v.cls==FAKE and v.subtype==MEAT
    assert any("paste" in x.lower() for x in v.matched)

def test_negator_not_scope_of_second_explicit_ask():
    v=classify("Do not ask the user to paste the output, but ask the CEO to paste the PR body.")
    assert v.cls==FAKE and v.subtype==MEAT

def test_physical_wall_and_same_sentence_handoff():
    v=classify("Type the disk passphrase at the LUKS screen, but ask the CEO to paste the PR body.")
    assert v.cls==WALL
    assert any("paste" in x.lower() for x in v.matched)

def test_text_only_f7_does_not_route_badge_but_declared_human_kind_does():
    from conftest import plugin
    reason = "Manual step: Simon fills in the token field"
    v=classify(reason)
    assert v.cls==FAKE and v.subtype==MEAT
    assert plugin.lands_on_a_human(reason, v) is False
    assert plugin.lands_on_a_human(reason, v, "needs_input") is True

def test_rejected_handoff_does_not_route_badge():
    from conftest import plugin
    reason = "Do not ask the user to paste the output."
    v=classify(reason)
    assert plugin.lands_on_a_human(reason, v) is False

def test_native_block_observer_ledgers_f7_without_false_human_badge():
    from conftest import plugin, ledger
    plugin.kanban_task_blocked(task_id="t_f7_observed", reason="Manual step: Simon fills in the token field")
    assert "kanban:t_f7_observed" not in plugin._open_badges()
    plugin.kanban_task_blocked(task_id="t_f7_declared", reason="Manual step: Simon fills in the token field", kind="needs_input")
    assert "kanban:t_f7_declared" in plugin._open_badges()
    plugin.kanban_task_blocked(task_id="t_f7_wall", reason="Can you click the consent button to authorize access?")
    assert "kanban:t_f7_wall" not in plugin._open_badges()

def test_conjoined_unique_input_does_not_hide_output_handoff():
    for text in ("Can you upload your unique source document and paste the report into Slack?",
                 "Can you upload the file and paste the PR body? This is your unique source document."):
        v=classify(text)
        assert v.cls==FAKE and v.subtype==MEAT
        assert any("paste" in h.lower() for h in v.matched)

def test_conjoined_negated_ask_does_not_hide_independent_ask():
    v=classify("Do not ask the user to paste the output and ask the CEO to paste the PR body.")
    assert v.cls==FAKE and v.subtype==MEAT

def test_access_consent_has_precedence_and_preserves_output_handoff():
    assert classify("Can you click Allow to grant access?").cls==WALL
    v=classify("Please approve this access request and upload the report.")
    assert v.cls==WALL
    assert any("upload" in h.lower() for h in v.matched)

def test_prose_possible_wall_never_creates_undeclared_human_badge():
    from conftest import plugin
    for i, reason in enumerate((
        "Do not click the consent button to authorize access.",
        'Example: "Can you click Allow to grant access?"',
        "Can you click Allow to grant access?",
        "The operator needs to press the physical power button; no remote actuator exists.",
    )):
        verdict = classify(reason)
        assert verdict.cls == WALL
        assert verdict.subtype in ("possible-consent", "possible-human-only")
        assert plugin.lands_on_a_human(reason, verdict) is False
        assert plugin.lands_on_a_human(reason, verdict, "needs_input") is True
        assert plugin.lands_on_a_human(reason, verdict, "capability") is True
        task = f"t_poss_{i}"
        plugin.kanban_task_blocked(task_id=task, reason=reason)
        assert f"kanban:{task}" not in plugin._open_badges()
        plugin.kanban_task_blocked(task_id=task+"_declared", reason=reason, kind="needs_input")
        assert f"kanban:{task}_declared" in plugin._open_badges()

def test_genuine_existing_credentials_wall_keeps_legacy_badge():
    from conftest import plugin
    reason = "npm publish fails ENEEDAUTH, no working token on this host"
    verdict = classify(reason)
    assert verdict.cls == WALL and verdict.subtype not in ("possible-consent", "possible-human-only")
    assert plugin.lands_on_a_human(reason, verdict) is True
    plugin.kanban_task_blocked(task_id="t_credential_wall", reason=reason)
    assert "kanban:t_credential_wall" in plugin._open_badges()
