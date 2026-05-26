"""
ZhuqueTech API — Python Usage Examples
Requires: pip install openai
"""

from openai import OpenAI

# ============ Configuration ============
API_KEY = "sk-your-key-here"  # Get yours at @zhuque_api_bot
BASE_URL = "https://api.deepseek.com/v1"

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

# ============ Basic Chat (V4 Pro) ============
def chat():
    """Simple chat completion with DeepSeek V4 Pro"""
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is the capital of France?"}
        ]
    )
    return response.choices[0].message.content

# ============ Streaming (V4 Flash) ============
def stream_chat():
    """Streaming response with DeepSeek V4 Flash"""
    stream = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[{"role": "user", "content": "Write a poem about AI"}],
        stream=True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)

# ============ Multi-turn Conversation ============
def multi_turn():
    """Multi-turn conversation with context"""
    messages = [
        {"role": "system", "content": "You are a coding expert."},
        {"role": "user", "content": "Write a Python function to find prime numbers"}
    ]
    
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=messages
    )
    assistant_reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": assistant_reply})
    messages.append({"role": "user", "content": "Now optimize it for large numbers"})
    
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=messages
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("=== Basic Chat ===")
    print(chat())
    print("\n=== Streaming ===")
    stream_chat()
    print("\n=== Multi-turn ===")
    print(multi_turn())
