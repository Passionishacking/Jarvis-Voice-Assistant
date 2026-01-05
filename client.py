from google import genai
from google.genai import types as genai_types

client = genai.Client(
    api_key="AIzaSyD136HqHxR4VbtnKvtGtt1y0EZm3DUY9ek",
)

try:
    response = client.models.generate_content(
        model= "gemini-2.5-flash",
        contents= "Answer in one short, simple sentence, "
        "using only plain text letters, numbers, and spaces. "
        "Do not use bullet points, asterisks, emojis, or any symbols."
        "\nQuestion: Explain how AI works for a beginner.",
    )
except Exception as e:
    print(e)

print(response.text)
