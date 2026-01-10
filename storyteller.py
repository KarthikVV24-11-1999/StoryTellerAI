from llm import call_llm

PROMPT_PATH = "prompts/storyteller.txt"

def load_prompt():
    with open(PROMPT_PATH, "r") as f:
        return f.read()

def generate_story(user_request: str, meta: dict) -> str:
    base_prompt = load_prompt()
    prompt = base_prompt.format(
        user_request=user_request,
        category=meta.get("category", "friendship"),
        age_band=meta.get("age_band", "5-10"),
        tone=meta.get("tone", "gentle")
    )

    temperature_map = {
        "adventure": 0.85,
        "friendship": 0.8,
        "calming": 0.6
    }
    temperature = temperature_map.get(meta.get("category", "friendship"), 0.8)

    story = call_llm(prompt, temperature=temperature, max_tokens=700)
    return story
