import json
import os

MEMORY_PATH = "memory/user_feedback.json"


def load_user_feedback():
    if not os.path.exists(MEMORY_PATH):
        return {}
    with open(MEMORY_PATH, "r") as f:
        return json.load(f)


def save_user_feedback(store):
    os.makedirs(os.path.dirname(MEMORY_PATH), exist_ok=True)
    with open(MEMORY_PATH, "w") as f:
        json.dump(store, f, indent=2)


def add_user_feedback(store, category, feedback):
    store.setdefault(category, []).append(feedback)
