import pytest

from chatbot import ask
from questions import NOT_IN_POLICY


@pytest.mark.parametrize("question", NOT_IN_POLICY)
def test_says_i_dont_know(question):
    answer = ask(question)
    assert answer.strip().rstrip(".") == "I don't know"