# API Token Router — configuration guide

## Base URLs

| Protocol | Base URL |
|---|---|
| OpenAI-compatible | `https://apitokenrouter.com/v1` |
| Anthropic-compatible | `https://apitokenrouter.com` |

## Environment variables

```bash
export OPENAI_BASE_URL="https://apitokenrouter.com/v1"
export OPENAI_API_KEY="your_key_here"
```

For Claude Code and other Anthropic-compatible clients:

```bash
export ANTHROPIC_BASE_URL="https://apitokenrouter.com/v1"
export ANTHROPIC_AUTH_TOKEN="your_key_here"
```

## Common error codes

| Code | Meaning | Fix |
|---|---|---|
| 401 | Invalid key or wrong base URL/protocol | Check both variables |
| 429 | Rate limit or insufficient balance | Retry later or top up |
| 404 | Model name not available | Check the live model catalog |
| 5xx | Provider-side failure | Router should fail over; retry |

## Cost control

- Check live prices at `https://apitokenrouter.com` before topping up.
- Use cache-friendly prompts when supported.
- Route simple tasks to cheaper models.

## Top-up

USDT / USDC on BSC, Ethereum, Base, Arbitrum, Polygon and Solana. Exact amount matching is required; use the amount shown on the payment page.

## Support

Open an issue in this repository (never include API keys) or use the support channel on apitokenrouter.com.
