"""Recommends game difficulty adjustments for each player.
Analyzes scores to suggest easier or harder challenges.
Helps improve learning outcomes through personalization."""


from statistics import mean

class DifficultyAdjuster:
    def __init__(self, players):
        self.players = players

    def recommend_difficulty(self):
        print("\n🎯 Difficulty Adjustment Suggestions")
        print("-" * 40)

        for pid, player in self.players.items():
            scores = [s.score for s in player.sessions]
            if not scores:
                print(f"Player {pid}: No data")
                continue

            avg = mean(scores)
            if avg >= 80:
                suggestion = "Increase difficulty"
            elif avg < 50:
                suggestion = "Offer remedial content"
            else:
                suggestion = "Maintain current level"

            print(f"Player {pid} (avg: {avg:.2f}): {suggestion}")

    def get_difficulty_recommendations(self):
        """
        Returns a dictionary of player_id: suggestion
        """
        recommendations = {}
        for pid, player in self.players.items():
            scores = [s.score for s in player.sessions]
            if not scores:
                recommendations[pid] = "No data"
                continue

            avg = mean(scores)
            if avg >= 80:
                recommendations[pid] = "Increase difficulty"
            elif avg < 50:
                recommendations[pid] = "Offer remedial content"
            else:
                recommendations[pid] = "Maintain current level"
        return recommendations
