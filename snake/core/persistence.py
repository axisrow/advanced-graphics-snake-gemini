"""
Persistence Management for Premium Snake.

This module handles loading and saving game data, such as high scores.
"""
import json
import os

SAVE_PATH = "save/highscore.json"

def load_highscore() -> int:
    """Loads the high score from the save file."""
    if not os.path.exists(SAVE_PATH):
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(SAVE_PATH), exist_ok=True)
        save_highscore(0)
        return 0
    
    try:
        with open(SAVE_PATH, "r") as f:
            data = json.load(f)
            return data.get("highscore", 0)
    except (json.JSONDecodeError, IOError):
        return 0

def save_highscore(score: int):
    """Saves the high score to the save file."""
    os.makedirs(os.path.dirname(SAVE_PATH), exist_ok=True)
    try:
        with open(SAVE_PATH, "w") as f:
            json.dump({"highscore": score}, f)
    except IOError as e:
        print(f"Error saving highscore: {e}")
