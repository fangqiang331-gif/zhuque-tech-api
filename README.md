# ZhuqueTech API — DeepSeek V4 Pro + Flash

[![Telegram Bot](https://img.shields.io/badge/Buy%20API%20Keys-@zhuque__api__bot-2CA5E0?style=flat&logo=telegram&logoColor=white)](https://t.me/zhuque_api_bot)
[![Channel](https://img.shields.io/badge/Channel-@zhuqueai-2CA5E0?style=flat&logo=telegram&logoColor=white)](https://t.me/zhuqueai)

**The most affordable DeepSeek V4 Pro API access — up to 6x cheaper than competitors.**

| Platform | Price per 5M tokens |
|----------|-------------------:|
| **ZhuqueTech** | **$1.2** |
| Qwen-Max | $7.2 |
| OpenAI GPT-4o | $25.0 |

## ✨ Features

- **DeepSeek V4 Pro** — #1 reasoning model in its price class
- **DeepSeek V4 Flash** — Lightning fast, 1M context window
- **Unlimited usage** — no token caps on any plan
- **10 concurrent connections** on all cards
- **USDT (TRC-20) payment** — fast, private, global
- **Instant delivery** — get your key in minutes

## 📦 Plans

| Plan | Price | Usage | Concurrent |
|------|-----:|:-----:|:----------:|
| 🌙 **Daily Card** | **$2.9** | Unlimited | 10 |
| 📅 **Weekly Card** | **$19.9** | Unlimited | 10 |
| 🗓️ **Monthly Card** | **$79.9** | Unlimited | 10 |

> 💡 **Why so cheap?** We bulk-buy through institutional channels and pass the savings to you. Same DeepSeek V4 Pro API — fraction of the price.

## 🚀 Quick Start

### 1. Buy your API key

👉 [**@zhuque_api_bot**](https://t.me/zhuque_api_bot) on Telegram

Just send `/start` and choose your plan. Pay with USDT (TRC-20).

### 2. Use your key

#### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.deepseek.com/v1",
    api_key="sk-your-key-here"  # Your ZhuqueTech API key
)

# DeepSeek V4 Pro (reasoning)
response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[{"role": "user", "content": "Explain quantum computing in simple terms"}]
)
print(response.choices[0].message.content)

# DeepSeek V4 Flash (fast)
response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "user", "content": "Write a Python function to sort a list"}]
)
print(response.choices[0].message.content)
```

#### cURL

```bash
# DeepSeek V4 Pro
curl -s https://api.deepseek.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-your-key-here" \
  -d '{
    "model": "deepseek-v4-pro",
    "messages": [{"role": "user", "content": "Hello, how are you?"}]
  }'
```

#### Node.js / TypeScript

```typescript
import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://api.deepseek.com/v1',
  apiKey: 'sk-your-key-here'
});

const response = await client.chat.completions.create({
  model: 'deepseek-v4-pro',
  messages: [{ role: 'user', content: 'Tell me a joke' }]
});

console.log(response.choices[0]?.message?.content);
```

## 🔧 API Reference

Compatible with the **OpenAI API format**. Just change the `base_url` and `api_key`.

| Parameter | Value |
|-----------|-------|
| Base URL | `https://api.deepseek.com/v1` |
| Models | `deepseek-v4-pro`, `deepseek-v4-flash` |
| Auth | Bearer token in Authorization header |
| Context | 1M tokens (V4 Flash) / 128K (V4 Pro) |

## 💬 Support

- Telegram: [@zhuque_api_bot](https://t.me/zhuque_api_bot) (buy keys)
- Channel: [@zhuqueai](https://t.me/zhuqueai) (updates)
- Support: @zhuque_support on Telegram

## 📜 License

This repository is for documentation purposes. API usage is subject to DeepSeek's terms of service.

---

*Made with ❤️ by ZhuqueTech*
