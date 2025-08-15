"""
test_main.py - Unit tests for the Educational Game Score Analyzer CLI project.

This module contains unit tests for key analytics components in the system:
- ScoreAnalyzer: verifies average score calculation per player
- SkillTracker: tests skill mastery count across sessions
- EngagementAnalyzer: ensures tracking of player engagement duration
- DifficultyAdjuster: checks adaptive difficulty recommendation logic

"""
import sys
from pathlib import Path

# Add root directory to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import unittest
from models.player import Player
from models.session import GameSession
from analytics.score_analyzer import ScoreAnalyzer
from analytics.skill_tracker import SkillTracker
from analytics.engagement import EngagementAnalyzer
from analytics.difficulty import DifficultyAdjuster

class TestScoreAnalyzer(unittest.TestCase):
    def test_average_scores(self):
        players = {
            "p1": Player("p1"),
            "p2": Player("p2")
        }
        players["p1"].add_session(GameSession("s1", "p1", 90, ["Math"], 30))
        players["p1"].add_session(GameSession("s2", "p1", 70, ["Science"], 25))
        players["p2"].add_session(GameSession("s3", "p2", 60, ["Math"], 20))

        analyzer = ScoreAnalyzer(players)
        avg_scores = analyzer.get_average_scores()

        self.assertEqual(avg_scores["p1"], 80)
        self.assertEqual(avg_scores["p2"], 60)

class TestSkillTracker(unittest.TestCase):
    def test_skill_counting(self):
        player = Player("p1")
        player.add_session(GameSession("s1", "p1", 85, ["Math", "Science"], 30))
        player.add_session(GameSession("s2", "p1", 75, ["Math", "Reading"], 20))

        tracker = SkillTracker({"p1": player})
        counts = tracker.get_skill_mastery_counts()

        self.assertEqual(counts["Math"], 2)
        self.assertEqual(counts["Science"], 1)
        self.assertEqual(counts["Reading"], 1)

class TestEngagementAnalyzer(unittest.TestCase):
    def test_engagement_stats(self):
        player = Player("p1")
        player.add_session(GameSession("s1", "p1", 80, [], 10))
        player.add_session(GameSession("s2", "p1", 85, [], 20))

        analyzer = EngagementAnalyzer({"p1": player})
        durations = analyzer.get_all_durations()

        self.assertEqual(durations, [10, 20])
        self.assertEqual(sum(durations), 30)

class TestDifficultyAdjuster(unittest.TestCase):
    def test_recommend_difficulty(self):
        player = Player("p1")
        player.add_session(GameSession("s1", "p1", 90, [], 20))
        player.add_session(GameSession("s2", "p1", 95, [], 20))

        adjuster = DifficultyAdjuster({"p1": player})
        recommendations = adjuster.get_difficulty_recommendations()

        self.assertEqual(recommendations["p1"], "Increase difficulty")

if __name__ == "__main__":
    unittest.main()
