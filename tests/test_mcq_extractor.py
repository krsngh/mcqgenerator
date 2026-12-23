import io
import json
import os

os.environ.setdefault("OPENAI_API_KEY", "test-key")

import fitz
import pytest
from langchain_core.language_models.fake_chat_models import FakeListChatModel

import mcq_extractor

QUIZ = {
    "1": {
        "mcq": "What do plants absorb?",
        "options": {"a": "Light", "b": "Sand", "c": "Iron", "d": "Salt"},
        "correct": "a",
    }
}


@pytest.fixture
def pdf():
    doc = fitz.open()
    doc.new_page().insert_text((72, 72), "Plants absorb light.")
    return io.BytesIO(doc.tobytes())


def use_replies(monkeypatch, quiz_reply):
    llm = FakeListChatModel(responses=[quiz_reply, "Good quiz."])
    monkeypatch.setattr(mcq_extractor.quiz_chain, "llm", llm)
    monkeypatch.setattr(mcq_extractor.review_chain, "llm", llm)


def test_returns_a_row_per_question(monkeypatch, pdf):
    use_replies(monkeypatch, "### RESPONSE_JSON\n" + json.dumps(QUIZ))

    rows = mcq_extractor.generate_and_evaluate_mcqs(pdf, 1, "Biology", "simple")

    assert rows == [
        {
            "MCQ": "What do plants absorb?",
            "Choices": "a: Light | b: Sand | c: Iron | d: Salt",
            "Correct": "a",
        }
    ]


def test_reply_without_json_returns_no_rows(monkeypatch, pdf):
    use_replies(monkeypatch, "Sorry, I cannot do that.")

    assert mcq_extractor.generate_and_evaluate_mcqs(pdf, 1, "Biology", "simple") == []
