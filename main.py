from analyzer import analyze_request
from storyteller import generate_story
from judge import judge_story
from refiner import refine_story
from memory import (
    load_user_feedback,
    save_user_feedback,
    add_user_feedback
)

MAX_JUDGE_REFINEMENTS = 3


def main():
    print("\nBedtime Story Generator\n")
    user_request = input("Story request: ")

    # Load persistent user feedback
    feedback_store = load_user_feedback()

    # Analyze request
    meta = analyze_request(user_request)
    meta["user_request"] = user_request
    meta["past_user_preferences"] = feedback_store.get(meta["category"], [])[-3:]

    # Generate initial story
    story = generate_story(user_request, meta)

    # Judge-driven refinement
    for i in range(1, MAX_JUDGE_REFINEMENTS + 1):
        judgment = judge_story(story, meta)

        print(f"\nJudge Iteration {i}")
        print(f"Score: {judgment['overall_score']}")
        print("Suggested Improvements:")
        for idx, item in enumerate(judgment.get("improvement_actions", []), start=1):
            print(f"  {idx}. {item}")

        if not judgment.get("improvement_actions"):
            break

        story = refine_story(story, judgment["improvement_actions"], meta)

    # Show refined story
    print("\nStory After Judge Refinement:\n")
    print(story)

    # Unlimited user refinement loop
    while True:
        answer = input("\nWould you like to make changes? (yes/no): ").strip().lower()
        if answer != "yes":
            break

        change_request = input("Describe the change: ").strip()
        if not change_request:
            continue

        story = refine_story(story, [change_request], meta)
        add_user_feedback(feedback_store, meta["category"], change_request)
        save_user_feedback(feedback_store)

        print("\nUpdated Story:\n")
        print(story)

    print("\nFinal Story:\n")
    print(story)


if __name__ == "__main__":
    main()
