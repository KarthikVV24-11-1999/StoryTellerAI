import os
import openai

def call_llm(prompt: str, max_tokens=700, temperature=0.1) -> str:
    """
    Calls the OpenAI ChatCompletion API.
    """
    openai.api_key = os.getenv("OPENAI_API_KEY")
    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=temperature
    )
    return resp.choices[0].message["content"]
