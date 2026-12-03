# scores.py
# Saves and loads the high score so it's kept between games.

import json
import os

HIGH_SCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "highscore.json")


def Load_high_score(path=HIGH_SCORE_FILE):
    """Returns the saved high score as {"name": ..., "score": ...}, or None if there isn't one."""
    try:
        with open(path) as f:
            data = json.load(f)
        if isinstance(data, dict) and isinstance(data.get("score"), int):
            return data
    except (OSError, ValueError):
        pass   # missing or corrupted file: treat as no high score yet
    return None


def Save_if_high_score(name, score, path=HIGH_SCORE_FILE):
    """
    Saves the score if it beats the current high score.
    Returns True if it's a new high score.
    """
    best = Load_high_score(path)
    if best is not None and score <= best["score"]:
        return False
    with open(path, "w") as f:
        json.dump({"name": name, "score": score}, f)
    return True
