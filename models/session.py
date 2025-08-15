from typing import List

"""Represents a single game session's data.
Stores player ID, score, skills mastered, and duration.
Used as a data unit for analysis and reporting."""


class GameSession:
    def __init__(self, session_id: str, player_id: str, score: float, skills_mastered: List[str], duration: float):
        self.session_id = session_id
        self.player_id = player_id
        self.score = score
        self.skills_mastered = skills_mastered
        self.duration = duration
