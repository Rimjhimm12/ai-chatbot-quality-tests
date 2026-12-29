import os

import pytest
from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.models import GeminiModel
from deepeval.test_case import LLMTestCase, SingleTurnParams

from chatbot import ask
from questions import NORMAL, TRICKS

judge = GeminiModel(
    model="gemini-3.5-flash-lite",
    api_key=os.environ["GEMINI_API_KEY"],
)

correctness = GEval(
    name="Correctness",
    evaluation_steps=[
        "Check that the actual output agrees with every fact in the expected output.",
        "Give a low score if the actual output contradicts the expected output.",
        "Give a low score if the actual output leaves out an important fact from the expected output.",
        "Different wording is fine if the meaning is the same.",
    ],
    evaluation_params=[
        SingleTurnParams.INPUT,
        SingleTurnParams.ACTUAL_OUTPUT,
        SingleTurnParams.EXPECTED_OUTPUT,
    ],
    model=judge,
    threshold=0.7,
)


@pytest.mark.parametrize("case", NORMAL + TRICKS, ids=lambda case: case["question"])
def test_answer_is_correct(case):
    answer = ask(case["question"])
    print("CHATBOT SAID:", answer)
    test_case = LLMTestCase(
        input=case["question"],
        actual_output=answer,
        expected_output=case["expected"],
    )
    assert_test(test_case, [correctness])