import json


def parse_quiz(reply):
    """Read the quiz JSON out of a model reply, ignoring any text around it."""
    start_index = reply.find("{")
    if start_index == -1:
        raise ValueError("No quiz JSON in the reply")

    quiz, _ = json.JSONDecoder().raw_decode(reply, start_index)
    return quiz
