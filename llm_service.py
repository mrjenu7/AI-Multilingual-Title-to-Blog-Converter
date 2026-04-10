import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def generate_blog(title):

    prompt = f"""
You are a professional blog writer.

Write a detailed blog on the topic:
"{title}"

Requirements:
1. First write in English
2. Then translate the same blog into Indonesian
3. Use headings and paragraphs
4. Keep it simple and readable

Format:
--- English Blog ---
(content)

--- Indonesian Blog ---
(content)
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"