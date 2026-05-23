import json
import os

def load_words(filepath='data/words.json'):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}. Loading default fallback.")
        return []
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_leaderboard(scores, filepath='saves/leaderboard.json'):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(scores, f, indent=4, ensure_ascii=False)
