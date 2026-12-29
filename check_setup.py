import os
key = os.environ.get("GEMINI_API_KEY")
print("Key found:", bool(key))