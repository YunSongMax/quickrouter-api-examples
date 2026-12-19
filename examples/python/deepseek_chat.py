import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["QUICKROUTER_API_KEY"],
    base_url="https://api.quickrouter.ai/v1",
)

response = client.chat.completions.create(
    model="deepseek-v4.1-flash",
    messages=[
        {"role": "user", "content": "Explain what an API proxy is."},
    ],
)

print(response.choices[0].message.content)
