#!/bin/bash
# ZhuqueTech API — cURL Usage Examples
# Get your API key at @zhuque_api_bot

API_KEY="sk-your-key-here"
BASE_URL="https://api.deepseek.com/v1"

echo "=== DeepSeek V4 Pro - Basic Chat ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "deepseek-v4-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in 3 sentences"}
    ]
  }' | python3 -m json.tool

echo ""
echo "=== DeepSeek V4 Flash - Streaming ==="
curl -s -N "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "deepseek-v4-flash",
    "messages": [
      {"role": "user", "content": "Count from 1 to 5"}
    ],
    "stream": true
  }'
