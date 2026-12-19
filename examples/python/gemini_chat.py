import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["QUICKROUTER_API_KEY"],
    base_url="https://api.quickrouter.ai/v1",
)

response = client.chat.completions.create(
    model="gemini-4-neon",
    messages=[
        {"role": "user", "content": "Compare Claude and Gemini in one sentence."},
    ],
)

print(response.choices[0].message.content)
