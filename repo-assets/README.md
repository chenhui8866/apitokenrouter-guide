# API Token Router

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![OpenAI compatible](https://img.shields.io/badge/API-OpenAI%20%2B%20Anthropic-7c3aed)](https://apitokenrouter.com/docs)
[![Website](https://img.shields.io/badge/site-apitokenrouter.com-0ea5e9)](https://apitokenrouter.com)
[![Models](https://img.shields.io/badge/models-live%20pricing-16a34a)](https://apitokenrouter.com)

<p align="center">
  <img src="assets/banner.svg" alt="API Token Router — one gateway, many models" width="820">
</p>

<p align="center">
  <b>One API key. One endpoint. Every major model.</b><br>
  OpenAI-compatible and Anthropic-compatible routing with live price comparison and automatic failover.
  <br><br>
  <a href="https://apitokenrouter.com"><b>Visit apitokenrouter.com</b></a> ·
  <a href="https://apitokenrouter.com/dashboard">Get an API key</a> ·
  <a href="docs/GUIDE.md">Full guide</a>
</p>

---

## Why a router?

Model prices vary by provider, region, and time. A router sits between your app and the providers so you can switch models without rewriting code, compare prices before spending, and fail over when one provider is down.

| Without a router | With API Token Router |
|---|---|
| One key per provider | **One key** for all models |
| Hard-coded vendor SDKs | **OpenAI / Anthropic compatible** endpoint |
| Manual price checking | **Live price comparison** in the marketplace |
| Manual failover | **Automatic failover** across suppliers |
| Scattered usage logs | **One bill, one usage log** |

## What's inside this repo

```text
apitokenrouter-guide/
├─ assets/          logo, banner and product screenshot
├─ examples/        Python · Node.js · curl — ready to run
├─ docs/GUIDE.md    configuration, error codes, cost tips
└─ README.md        you are here
```

## Preview

<p align="center">
  <img src="assets/homepage.png" alt="API Token Router homepage" width="820">
</p>

## Quick start

```bash
export OPENAI_BASE_URL="https://apitokenrouter.com/v1"
export OPENAI_API_KEY="your_key_here"
```

```python
from openai import OpenAI

client = OpenAI()  # reads the two variables above
resp = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(resp.choices[0].message.content)
```

More: [Python](examples/python.py) · [Node.js](examples/node.js) · [curl](examples/curl.sh)

## Features

- **Unified protocol** — `/v1/chat/completions` and Anthropic Messages compatibility
- **Model marketplace** — compare supplier quotes before you call
- **Smart routing** — pick by price, latency, or availability
- **Adaptive failover** — retry on another supplier automatically
- **Crypto top-up** — USDT / USDC on six networks
- **Usage dashboard** — per-model cost and request logs

## Cost tips

1. Compare live prices at [the model marketplace](https://apitokenrouter.com) before topping up.
2. Use prompt caching where the provider supports it — cache tokens can be a fraction of input cost.
3. Route cheap tasks to small models; reserve frontier models for hard tasks.

See [docs/GUIDE.md](docs/GUIDE.md) for error codes, base URLs, and network details.

## FAQ

**Do I need keys from every provider?** No. Create one key on apitokenrouter.com.

**Can I use Claude Code / Codex?** Yes — point their base URL and token at the gateway.

**How do I know what a call cost?** Check the usage dashboard; each request is logged by model and tokens.

## Roadmap

- [x] Multi-provider routing
- [x] Live price marketplace
- [x] Crypto top-up (6 networks)
- [ ] More regional endpoints
- [ ] SDK examples for Go and Rust

## Contributing

Issues and pull requests are welcome. Do not post API keys or tokens in issues.

## License

MIT — see [LICENSE](LICENSE).

---

<p align="center">Built for developers who would rather ship than compare provider invoices.</p>
