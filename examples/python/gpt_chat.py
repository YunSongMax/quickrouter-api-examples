import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["QUICKROUTER_API_KEY"],
    base_url="https://api.quickrouter.ai/v1",
)

response = client.chat.completions.create(
    model="gpt-6.2-sol",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Write a one-line intro for QuickRouter API."},
    ],
)

print(response.choices[0].message.content)
