import requests
from memory import get_memory

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = "your_api_key_here"

def doraemon_memory_gadget(user_input):

    memory = get_memory()

    messages = memory + [
        {"role": "user", "content": user_input}
    ]

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": messages
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"