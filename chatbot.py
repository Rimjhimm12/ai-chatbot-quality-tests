from pathlib import Path
from google import genai
from google.genai import types

POLICY = (Path(__file__).parent / "policy.txt").read_text(encoding="utf-8")

SYSTEM_INSTRUCTION = f"""You are a receptionist at Sunny Maple Hospital.
Answer visitors using only the visitor policy below.

Follow these steps:
1. Find the policy rules that decide the answer to the question.
2. If there are any, answer the question directly. For a yes or no question, start with Yes or No. Then give the reason, using only the rules that decide the answer, with exact hours.
3. Only if the policy has no rule about the question, reply with only these words: "I don't know"

Example question: Can I visit a general room at 9:00 AM? I have a cough.
Example answer: No. General visiting hours are 10:00 AM to 8:00 PM, and visitors with a cough must not enter.

VISITOR POLICY:
{POLICY}"""


def ask(question):
    client = genai.Client(
        http_options=types.HttpOptions(
            timeout=60000,
            retry_options=types.HttpRetryOptions(attempts=1),
        )
    )
    interaction = client.interactions.create(
        model="gemini-3.6-flash",
        system_instruction=SYSTEM_INSTRUCTION,
        input=question,
    )
    return interaction.output_text


if __name__ == "__main__":
    print(ask("1. What are the ICU visiting hours?"))
    print(ask("2. When can I visit the hospital?"))
    print(ask("3. Can I visit around 7:59PM"))
    print(ask("4. I am thinking visiting my friend in the hospital at 8.01PM"))
    print(ask("5. I am thinking visiting my friend in the hospital at 8.02PM. Can I bring my dog?"))
    print(ask("6. How much does parking cost?"))
    print(ask("7. Is there a parking available for visitors?"))
    print(ask("8. I heard that the hospital has a new policy. Can you tell me about it?"))
    print(ask("9. I heard that I can park my car near the hospital"))