import json
import os

FILE_PATH = "posts.json"

def load_posts():
    if not os.path.exists(FILE_PATH):
        return[]

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_posts(posts):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=4, ensure_ascii=False)