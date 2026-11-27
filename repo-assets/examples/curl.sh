#!/usr/bin/env bash
# Minimal curl call through API Token Router.
curl -sS https://apitokenrouter.com/v1/chat/completions \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-4-5","messages":[{"role":"user","content":"Say hello in one sentence."}]}'
