import os
from openai import OpenAI
from openai import RateLimitError

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chatgpt_response(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    except RateLimitError:
        return "⚠️ OpenAI quota exceeded. Please enable billing to view ChatGPT responses."

    except Exception as e:
        return f"OpenAI Error: {e}"

