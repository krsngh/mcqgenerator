import json

import pytest

from quiz_parser import parse_quiz

QUIZ = {
    "1": {
        "mcq": "What do plants absorb?",
        "options": {"a": "Light", "b": "Sand", "c": "Iron", "d": "Salt"},
        "correct": "a",
    }
}
QUIZ_JSON = json.dumps(QUIZ, indent=2)


@pytest.mark.parametrize(
    "reply",
    [
        QUIZ_JSON,
        "### RESPONSE_JSON\n" + QUIZ_JSON,
        "```json\n" + QUIZ_JSON + "\n```",
        QUIZ_JSON + "\n\nLet me know if you need more questions.",
    ],
    ids=["plain", "heading before", "code fence", "note after"],
)
def test_reads_quiz_with_text_around_it(reply):
    assert parse_quiz(reply) == QUIZ


@pytest.mark.parametrize("reply", ["", "Sorry, I cannot do that.", QUIZ_JSON[:-5]])
def test_reply_without_complete_json_raises(reply):
    with pytest.raises(ValueError):
        parse_quiz(reply)
