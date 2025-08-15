"""Loads game data from CSV and JSON files.
Supports file listing and data extraction from disk.
Handles encoding and structure validation."""


import os
import csv
import json
from typing import List, Dict, Any
from models.session import GameSession
def list_files(folder: str, extension: str) -> List[str]:
    """Return a list of files with a given extension in a folder."""
    return [f for f in os.listdir(folder) if f.endswith(extension)]


import ast  # safer than eval

def load_csv(filepath):
    sessions = []
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                session = GameSession(
                    session_id=row["session_id"],
                    player_id=row["player_id"],
                    score=float(row["score"]),
                    skills_mastered=ast.literal_eval(row["skills_mastered"]),
                    duration=float(row["duration"])
                )
                sessions.append(session)
            except Exception as e:
                print(f"❌ Error loading row: {row}\n➡️ {e}")
    return sessions

def load_json(filepath):
    sessions = []
    with open(filepath, encoding='utf-8') as jsonfile:
        data = json.load(jsonfile)
        for item in data:
            try:
                session = GameSession(
                    session_id=item["session_id"],
                    player_id=item["player_id"],
                    score=float(item["score"]),
                    skills_mastered=item["skills_mastered"],
                    duration=float(item["duration"])
                )
                sessions.append(session)
            except Exception as e:
                print(f"❌ Error loading JSON item: {item}\n➡️ {e}")
    return sessions



