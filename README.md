# API Token Router guides

[apitokenrouter.com](https://apitokenrouter.com) is an AI API gateway: one OpenAI-compatible and Anthropic-compatible endpoint that routes to multiple model providers, with live price comparison and automatic failover.

## What this repo is

Practical, copy-paste guides for developers who want to call Claude, GPT, Gemini and other models through a single API key.

## Quick start

1. Create an API key at https://apitokenrouter.com/dashboard
2. Set `OPENAI_BASE_URL` to the gateway endpoint and `OPENAI_API_KEY` to your key.
3. Call the `/v1/chat/completions` endpoint with any OpenAI SDK.

```bash
export OPENAI_BASE_URL="https://apitokenrouter.com/v1"
export OPENAI_API_KEY="your_key_here"
```

## Compare before you pay

Model prices differ widely between providers. Check live prices at https://apitokenrouter.com before topping up.

## More

- Website: https://apitokenrouter.com
- Docs: https://apitokenrouter.com/docs
