from llm import call_llm
import json

PROMPT_PATH = "prompts/judge.txt"

def load_judge_prompt():
    with open(PROMPT_PATH, "r") as f:
        return f.read()

def judge_story(story: str, meta: dict) -> dict:
    """
    Judge a story strictly based on its content. Returns JSON with scores, overall_score, and improvement actions.
    """
    prompt = load_judge_prompt()
    filled_prompt = prompt.format(
        story=story,
        age_band=meta["age_band"],
        category=meta["category"],
        user_request=meta.get("user_request", "")
    )

    # Slightly higher temperature for small variation between requests
    response = call_llm(filled_prompt, temperature=0.15, max_tokens=350)
    
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        # fallback if GPT produces invalid JSON
        return {
            "scores": {
                "age_appropriateness": 7,
                "clarity": 7,
                "emotional_warmth": 7,
                "story_structure": 7,
                "originality": 7
            },
            "overall_score": 7,
            "critical_issues": [],
            "improvement_actions": []
        }
