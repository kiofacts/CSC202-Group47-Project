"""Defines the Player class with session tracking.
Stores and manages all sessions played by each player.
Used by analytics modules for calculations."""

from typing import List
from models.session import GameSession

class Player:
    def __init__(self, player_id: str):
        self.player_id = player_id
        self.sessions: List[GameSession] = []

    def add_session(self, session: GameSession):
        self.sessions.append(session)

    def get_average_score(self) -> float:
        if not self.sessions:
            return 0.0
        total_score = sum(s.score for s in self.sessions)
        return total_score / len(self.sessions)

    def get_mastered_skills(self) -> List[str]:
        return list({skill for s in self.sessions for skill in s.skills_mastered})
