"""The extraction prompt's account rules (issue #79).

The model's behaviour cannot be tested offline; what can be is that the rules the resolver depends on are still in the
prompt, so that an edit which drops one fails here instead of silently folding every pocket into the main account again
(which is what happened before #79: 21 of 22 GXS statements came back as a single account).
"""

from ingestion_worker.extraction.prompts import EXTRACTION_PROMPT


def _flat(text: str) -> str:
    return " ".join(text.split())


PROMPT = _flat(EXTRACTION_PROMPT)


def test_a_named_pocket_is_its_own_account():
    assert "A named pocket is a separate account too." in PROMPT
    assert "Give the main account and EVERY pocket its own entry, even a pocket whose only rows are interest." in PROMPT


def test_a_pocket_is_identified_by_its_name_as_printed_case_and_spaces_kept():
    assert "A pocket's \"account_identifier\" is its heading copied exactly as printed, keeping its spaces" in PROMPT
    assert "two pockets whose names differ only in case are two different pockets" in PROMPT


def test_a_pockets_rows_and_balance_stay_with_the_pocket():
    assert "never move a pocket's rows into the main account's entry, and never leave a pocket out" in PROMPT
    assert "A pocket's \"closing_balance\" is the balance its own table ends on." in PROMPT


def test_the_split_rule_still_guards_against_invented_accounts():
    assert "a wrongly invented split is worse than a missed one" in PROMPT
    assert "or a named pocket as described in the next paragraph" in PROMPT
