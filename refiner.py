from llm import call_llm

PROMPT_PATH = "prompts/refiner.txt"

def load_refiner_prompt():
    with open(PROMPT_PATH, "r") as f:
        return f.read()

def refine_story(story: str, actions: list, meta: dict) -> str:
    """
    Refines the story based on improvement actions.
    """
    prompt = load_refiner_prompt()
    filled_prompt = prompt.format(
        story=story,
        actions="\n".join(actions),
        age_band=meta["age_band"]
    )

    # Higher temperature for creative refinements
    refined_story = call_llm(filled_prompt, temperature=0.7, max_tokens=700)
    return refined_story
