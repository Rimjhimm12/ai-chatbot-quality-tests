from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="What are the visiting hours at Sunny Maple Hospital?"
)

print(interaction.output_text)