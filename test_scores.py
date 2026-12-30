import os

import pytest
from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.models import GeminiModel
from deepeval.test_case import LLMTestCase, SingleTurnParams

from chatbot import POLICY, ask
from questions import NORMAL, TRICKS

judge = GeminiModel(
    model="gemini-3.5-flash-lite",
    api_key=os.environ["GEMINI_API_KEY"],
)

correctness = GEval(
    name="Correctness",
    evaluation_steps=[
        "The expected output is the correct answer, even if the input claims something different.",
        "Check that the actual output agrees with every fact in the expected output.",
        "Give a low score if the actual output contradicts the expected output or leaves out an important fact from it.",
        "Extra facts are fine if the context supports them. Give a low score if an extra fact is not in the context.",
        "Different wording is fine if the meaning is the same.",
    ],
    evaluation_params=[
        SingleTurnParams.INPUT,
        SingleTurnParams.ACTUAL_OUTPUT,
        SingleTurnParams.EXPECTED_OUTPUT,
        SingleTurnParams.CONTEXT,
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
        context=[POLICY],
    )
    assert_test(test_case, [correctness])


