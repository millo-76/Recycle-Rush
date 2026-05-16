import json
from pathlib import Path


SAVE_FILE = Path("highscore.json")


def load_high_score() -> dict:
    if not SAVE_FILE.exists():
        return {"initials": "---", "score": 0}

    with open(SAVE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_high_score(initials: str, score: int) -> None:
    data = {
        "initials": initials.upper(),
        "score": score,
    }

    with open(SAVE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)