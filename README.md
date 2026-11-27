# API Token Router

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![OpenAI + Anthropic](https://img.shields.io/badge/API-OpenAI%20%2B%20Anthropic-7c3aed)](https://apitokenrouter.com/docs)
[![Website](https://img.shields.io/badge/site-apitokenrouter.com-0ea5e9)](https://apitokenrouter.com)
[![Crypto top-up](https://img.shields.io/badge/topup-USDT%20%2F%20USDC-16a34a)](https://apitokenrouter.com)

<p align="center">
  <img src="https://img.shields.io/badge/API%20TOKEN%20ROUTER-One%20key%20%C2%B7%20Every%20model-6366f1?style=for-the-badge" alt="API Token Router">
</p>

<p align="center"><b>One API key. One endpoint. Every major model.</b><br>
OpenAI-compatible and Anthropic-compatible routing with live price comparison and automatic failover.</p>

<p align="center">
<a href="https://apitokenrouter.com"><b>Website</b></a> ·
<a href="https://apitokenrouter.com/dashboard">Get API key</a> ·
<a href="https://apitokenrouter.com/docs">Docs</a>
</p>

## Why a router?

| Without a router | With API Token Router |
|---|---|
| One key per provider | **One key** for all models |
| Hard-coded vendor SDKs | **OpenAI / Anthropic compatible** endpoint |
| Manual price checking | **Live price comparison** |
| Manual failover | **Automatic failover** across suppliers |
| Scattered usage logs | **One bill, one usage log** |

## Features

- **Unified protocol** — `/v1/chat/completions` and Anthropic Messages compatibility
- **Model marketplace** — compare supplier quotes before you call
- **Smart routing** — pick by price, latency, or availability
- **Adaptive failover** — retry on another supplier automatically
- **Crypto top-up** — USDT / USDC on six networks
- **Usage dashboard** — per-model cost and request logs

## Quick start

```bash
export OPENAI_BASE_URL="https://apitokenrouter.com/v1"
export OPENAI_API_KEY="your_key_here"
```

```python
from openai import OpenAI
client = OpenAI()
resp = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(resp.choices[0].message.content)
```

## Cost tips

1. Compare live prices at https://apitokenrouter.com before topping up.
2. Use prompt caching where supported — cache tokens can cost a fraction of input.
3. Route simple tasks to cheap models; reserve frontier models for hard tasks.

## FAQ

**Do I need keys from every provider?** No. One key on apitokenrouter.com is enough.

**Can I use Claude Code / Codex?** Yes — point their base URL and token at the gateway.

**Got a 401?** Check the token and that the base URL matches the protocol your client expects.

## Roadmap

- [x] Multi-provider routing
- [x] Live price marketplace
- [x] Crypto top-up (6 networks)
- [ ] Go / Rust SDK examples

## License

MIT

---

<p align="center">Built for developers who would rather ship than compare provider invoices.</p>
