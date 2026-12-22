import json
from types import SimpleNamespace

import pytest

from app.customers import Config, load_all, load_customer
from app.drafting import ClaudeDrafter, OfflineDrafter
from app.new_customer import create
from app.pipeline import PolicySearch, process, redact

CUSTOMERS = load_all()
CLINIC = CUSTOMERS["sunrise-clinic"]


def run(text, customer=CLINIC, drafter=None):
    return process(customer, PolicySearch(customer), drafter or OfflineDrafter(), text)


@pytest.mark.parametrize("text, expected", [
    ("mail ana@example.com now", "mail [EMAIL] now"),
    ("call (314) 555-0142", "call [PHONE]"),
    ("call +1 314.555.0142.", "call [PHONE]."),
    ("ssn 123-45-6789", "ssn [SSN]"),
    ("card 4111 1111 1111 1111 please", "card [CARD] please"),
    ("order 10492 on 2026-12-21", "order 10492 on 2026-12-21"),
])
def test_redaction(text, expected):
    assert redact(text) == expected


def test_draft_is_cited_and_uses_policy_words():
    result = run("Can I reschedule my appointment?")
    assert result.outcome == "drafted"
    assert result.team == "Scheduling"
    assert result.sources == ["front-desk#rescheduling-or-cancelling-an-appointment"]
    assert "$40 fee" in result.draft


def test_urgent_uses_fixed_wording_and_never_calls_the_drafter():
    class Exploding:
        name = "exploding"
        def draft(self, *args):
            raise AssertionError("must not be called")
    result = run("Dad has CHEST-PAIN, can I reschedule?", drafter=Exploding())
    assert result.urgent and result.draft == CLINIC.config.urgent_reply


@pytest.mark.parametrize("text", ["Do you offer acupuncture?", "Can I take ibuprofen with my new medication?", "???"])
def test_abstains(text):
    result = run(text)
    assert (result.outcome, result.draft, result.sources) == ("needs_human", "", [])


def claude(reply):
    calls = []
    def create_message(**kwargs):
        calls.append(kwargs)
        if isinstance(reply, Exception):
            raise reply
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=reply)])
    return ClaudeDrafter(SimpleNamespace(messages=SimpleNamespace(create=create_message)), "test-model"), calls


def test_claude_answer_is_used_and_private_data_is_not_sent():
    source = "billing-and-records#payment-plans-and-more-time-to-pay-a-bill"
    drafter, calls = claude(json.dumps({"answerable": True, "answer": "Yes, we can.", "sources": [source]}))
    result = run("Can I get a payment plan for my bill? ana@example.com", drafter=drafter)
    assert "Yes, we can." in result.draft and result.drafter == "claude"
    assert "ana@example.com" not in str(calls)


def test_claude_can_abstain():
    drafter, _ = claude('{"answerable": false, "answer": "", "sources": []}')
    assert run("Can I get a payment plan for my bill?", drafter=drafter).outcome == "needs_human"


@pytest.mark.parametrize("reply", [
    RuntimeError("down"), "not json", "{}",
    '{"answerable": true, "answer": "Free!", "sources": ["made-up"]}',
    '{"answerable": true, "answer": "Free!", "sources": []}',
])
def test_claude_failure_falls_back_to_policy_quote(reply):
    drafter, _ = claude(reply)
    result = run("Can I get a payment plan for my bill?", drafter=drafter)
    assert result.drafter == "offline"
    assert "interest-free" in result.draft and "Free!" not in result.draft


def test_config_typo_and_unknown_team_are_rejected():
    good = CLINIC.config.model_dump()
    with pytest.raises(ValueError):
        Config.model_validate({**good, "urgent_phrase": ["typo"]})
    with pytest.raises(ValueError):
        Config.model_validate({**good, "urgent_team": "Nobody"})


def test_new_customer_pack_works_without_code_changes(tmp_path):
    create("corner-bakery", "Corner Bakery", "food service", tmp_path)
    bakery = load_customer("corner-bakery", tmp_path)
    assert run("What are your opening hours?", bakery).outcome == "drafted"
    with pytest.raises(FileExistsError):
        create("corner-bakery", "Again", "food service", tmp_path)
    with pytest.raises(ValueError):
        create("../escape", "Bad", "x", tmp_path)
