from llm import call_llm

PROMPT_PATH = "prompts/analyzer.txt"

def load_prompt():
    with open(PROMPT_PATH, "r") as f:
        return f.read()

def analyze_request(user_request: str) -> dict:
    prompt = load_prompt().format(user_request=user_request)
    response = call_llm(prompt, temperature=0.2, max_tokens=100)
    import json
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {
            "category": "friendship",
            "age_band": "5-10",
            "tone": "gentle"
        }
