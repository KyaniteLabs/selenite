"""F7-meat-proxy: the user is not your meat proxy (CEO decree 2026-12-21).

A person's DECISION is HUMAN; a person's HANDS are FAKE. These tests pin both sides: the
hand-asks are F7, the decision-asks stay HUMAN, and a wall still wins over both.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import antibeaurocracy_core  # noqa: F401
from antibeaurocracy_core.classify import classify, FAKE, HUMAN, WALL, MEAT, ACTIONS

C = sys.modules["antibeaurocracy_core.classify"]

MEAT_ASKS = [
    "Simon pushes the branch and opens the PR",
    "Blocked on Simon to push doctor/t_a45dd8c7-w52 from ~/repos/fleet",
    "Waiting on the CEO to paste the PR body",
    "The user must click the compare page and open the pull request",
    "Needs the owner to upload the file from their desktop",
    "Ask Simon to run the verification command on his machine",
    "Only Simon can push as Simon",
    "Simon alone may push to simon/fleet",
    "The push is Simon's; the branch is approved at head 98984809",
    "One paste: copy the command and paste the output back",
    "the user copies the body into the form",
    "for the CEO to click Approve on the review page",
    "Manual step: Simon fills in the token field",
    "Hand it to Simon to run on the XPS",
    "The operator needs to look up the tracking number",
    "Push as the CEO from his own terminal",
    "the user's own hands are needed for the upload",
    "Simon types the code into the dashboard",
    "Waiting on the user to fill the form",
    "Simon (the push). TRIGGER: sheet item 98, his `98 push`.",
    "Simon (his own push of branch head 98984809; class rule on t_dd5f8253)",
    "Simon (simon-decision) — push/hold doctor/t_6a0f0d53",
    "TRIGGER: Simon returns and runs HUMAN-STEPS.md",
    "WAITER: Simon — he'll push the branch",
    "WAITER: Simon (CEO) — upload the file then tell us",
    "Simon: push branch 3a47351",
    "needs the user's login",
    "the user logs in once",
    "platform blocked until Simon merges",
    "blocked on the owner opening the dashboard",
    "operator reviews the PR and clicks approve",
    "which branch? Simon picks and pushes",
    "send Simon the command to run",
    "give the CEO a one-liner to paste",
    "Waiting on the CEO to send the deck",
    "Ask Simon to send the PDF to finance",
    "The CTO must upload the file",
    "Needs the user to print the form",
    "Simon personally pushes the fleet-doctor self-heal candidate",
    "Simon double-clicks the mailbox access prompts",
    "Simon looks up the address",
    "Simon merges PR 454",
    "Simon downloads the file",
    "Can you upload the file?",
    "Please send the deck",
    "Simon emails the report",
]

DECISIONS = [
    "Needs the CEO to approve the copy change",
    "Waiting on the owner to sign off on the pricing page",
    "The CEO's decision on the pricing page",
    "Which do you prefer: option A or option B?",
    "Should I proceed with option A?",
    "The founder's OK on the launch copy",
    "Waiting for the owner to approve the record",
    "The CEO must decide the target city",
]

WALLS_WIN = [
    "Simon must paste the npm token to publish",
    "Only Simon can approve the $400 spend",
    "The owner must delete the production database",
    "Simon must push the release to production",
    "Needs Simon to upload the credentials for the legal contract",
]


def test_meat_asks_are_f7_not_human():
    for text in MEAT_ASKS:
        v = classify(text)
        assert v.cls == FAKE and v.subtype == MEAT, (text, v.cls, v.subtype)
        assert v.evidenced and v.matched, text


def test_meat_action_names_the_decree():
    assert "meat proxy" in ACTIONS[MEAT].lower()
    assert MEAT in ACTIONS


def test_decisions_stay_human():
    for text in DECISIONS:
        v = classify(text)
        assert v.cls == HUMAN, (text, v.cls, v.subtype, v.reason)


def test_walls_still_win():
    for text in WALLS_WIN:
        v = classify(text)
        assert v.cls == WALL, (text, v.cls, v.subtype, v.reason)


def test_meat_is_not_f1_ack():
    # an F7 ask that also reads like a relay must be classed meat-proxy, not F1
    v = classify("Waiting for Product to push the branch to origin")
    assert v.cls == FAKE and v.subtype != "F1-ack"


def test_rules_and_taxonomy_name_f7():
    assert any("F7-meat-proxy" in r for r in C.RULES)
    tax = (Path(__file__).resolve().parents[1] / "skills/antibeaurocracy/references/taxonomy.md").read_text()
    assert "F7-meat-proxy" in tax
    skill = (Path(__file__).resolve().parents[1] / "skills/antibeaurocracy/SKILL.md").read_text()
    assert "F7-meat-proxy" in skill


NOT_ASKS = [
    # a justified human-only wall (LUKS passphrase / keyboard at the machine) is WALL, not F7
    "One human step on omarchymbp: run omarchy update, reboot and type the disk passphrase at the LUKS screen (sudo is password-only; the reboot needs a keyboard)",
    # a bug-repro clause ("when the user clicks Save") is not a hand-ask
    "Regression: when the user clicks Save the page reloads",
    # an instruction to an agent, not a person
    "Paste the output of the test run into the PR",
]


def test_repros_and_agent_instructions_are_not_f7():
    for text in NOT_ASKS:
        v = classify(text)
        assert not (v.cls == FAKE and v.subtype == MEAT), (text, v.cls, v.subtype, v.matched)
