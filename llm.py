import os
import requests
from typing import Optional
from dotenv import load_dotenv

# 🔥 Load .env automatically
load_dotenv()
key = os.getenv("OPENROUTER_API_KEY")

def call_llm(prompt: str, api_key: Optional[str] = None) -> str:
    """Call LLM using OpenRouter"""

    key = api_key or os.getenv("OPENROUTER_API_KEY")

    # ❗ Debug check
    if not key:
        return "⚠️ OPENROUTER_API_KEY not found in .env"

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}]
    }

    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)

        if response.status_code != 200:
            return f"⚠️ API Error: {response.text}"

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return f"⚠️ Error: {str(e)}"
    
    print("KEY:", key)
    print("Response status:", response.status_code)
    print("Response text:", response.text)