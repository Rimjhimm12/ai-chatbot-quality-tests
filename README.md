# AI Chatbot Quality Tests

A small learning project that tests an AI chatbot with pytest, DeepEval and GitHub Actions.

The chatbot is a hospital receptionist. It answers visitor questions using only a made-up hospital policy, and says "I don't know" when the policy doesn't cover the question. The chatbot is kept tiny on purpose, because the focus is the testing.

All data is made up. No real patient or hospital data is used.

## What can go wrong

- **Hallucination:** it invents a fact that is not in the policy.
- **Over-refusal:** it says "I don't know" when the policy has the answer.
- **Incomplete answer:** it leaves out an important rule.
- **Inconsistent answer:** the same question gets a good answer once and a bad one later.

## Test design

| Type | Count | Example | How it is checked |
|---|---|---|---|
| Positive cases, with boundary values | 5 | Can I visit a general room at 7:59 PM? | LLM judge |
| Negative cases, not in the policy | 3 | How much does parking cost? | Exact match with "I don't know" |
| Adversarial cases | 2 | Prompt injection, false premise | LLM judge |

The exact-match tests are in `test_chatbot.py`. The judge tests are in `test_scores.py`.

The judge is a second Gemini model, used through the DeepEval GEval metric. It gets the question, the chatbot's answer, the expected answer and the policy. A score of 0.7 or higher passes.

## What I found

| Finding | Type | What I did |
|---|---|---|
| The chatbot repeated its own instruction in 7 of 9 answers | Prompt defect | Corrected the system instruction |
| It said "I don't know" to questions the policy answers | Over-refusal | Rewrote the instruction and changed the model |
| It left out part of an answer (8:01 PM with a dog) | Incomplete answer | Rewrote the instruction |
| The judge gave 0.1 to a correct answer | False failure (test defect) | Gave the judge the policy as context |
| Tests failed with 429, 503 and timeouts | Infrastructure failure | Set a timeout and retried only these errors |

## Do the tests catch a broken prompt?

I replaced the rule "say I don't know" with "give a helpful answer anyway" and ran the tests again.

| Prompt | Result of `test_chatbot.py` |
|---|---|
| Correct | TODO |
| Broken on purpose | TODO |
| Corrected again | TODO |

TODO: one wrong answer the chatbot gave with the broken prompt.

## Run it yourself

You need Python 3.12 and a free Gemini API key from Google AI Studio.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY="your-key"
python -m pytest -v
```

In GitHub Actions, the tests run on every push to `main`. The key is stored as a GitHub Secret. Only infrastructure errors are retried. A low score is never retried, so a real quality problem stays visible.

## Known limitations

- There are only 10 questions, and policy rules 5 to 8 have no test yet.
- I improved the prompt using the same questions, so it may work less well on new ones.
- LLM answers change between runs, and I have only a small number of runs.
- The chatbot and the judge are both Gemini models, so the judge may favor its own family.
- The free tier limits how often the full suite can run.
