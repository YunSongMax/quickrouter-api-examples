from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://api.quickrouter.ai/",
)

response = client.chat.completions.create(
    model="gemini-2.5-pro",
    messages=[
        {"role": "user", "content": "Compare Claude and Gemini in one sentence."},
    ],
)

print(response.choices[0].message.content)
