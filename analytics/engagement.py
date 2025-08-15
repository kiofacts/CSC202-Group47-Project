"""Analyzes player engagement based on session durations.
Calculates averages and identifies highly engaged users.
Useful for measuring participation trends."""


from statistics import mean, median
from collections import defaultdict

class EngagementAnalyzer:
    def __init__(self, players):
        self.players = players

    def analyze_engagement(self):
        print("\n👥 Engagement Analysis")
        print("-" * 40)

        durations = []
        player_sessions = defaultdict(int)

        for player_id, player in self.players.items():
            for session in player.sessions:
                durations.append(session.duration)
                player_sessions[player_id] += 1

        if not durations:
            print("No session data available.")
            return

        print(f"Total Sessions: {sum(player_sessions.values())}")
        print(f"Average Duration: {mean(durations):.2f} mins")
        print(f"Median Duration: {median(durations):.2f} mins")
        print(f"Longest Session: {max(durations)} mins")
        print(f"Shortest Session: {min(durations)} mins")

        print("\n🔍 Sessions Per Player:")
        for pid, count in player_sessions.items():
            print(f"Player {pid}: {count} sessions")

        print("\n📶 Engagement Levels:")
        for pid, count in player_sessions.items():
            level = self._categorize_engagement(count)
            print(f"Player {pid}: {level}")

    def _categorize_engagement(self, session_count):
        """
        Categorize players based on number of sessions.
        """
        if session_count >= 10:
            return "High"
        elif session_count >= 5:
            return "Medium"
        else:
            return "Low"

    def get_all_durations(self):
        """
        Return all durations for testing or additional analytics.
        """
        return [s.duration for p in self.players.values() for s in p.sessions]
