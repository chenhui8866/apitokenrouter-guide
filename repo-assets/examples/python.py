"""Minimal OpenAI-compatible call through API Token Router."""
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.getenv("OPENAI_BASE_URL", "https://apitokenrouter.com/v1"),
    api_key=os.environ["OPENAI_API_KEY"],
)

resp = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[{"role": "user", "content": "Explain prompt caching in two sentences."}],
)
print(resp.choices[0].message.content)
