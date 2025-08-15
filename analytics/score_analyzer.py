"""Handles analysis of player scores.
Includes average calculations, top performer rankings, and score distributions.
Used for both CLI output and report generation."""


from statistics import mean, stdev
from collections import defaultdict

class ScoreAnalyzer:
    def __init__(self, players):
        self.players = players

    def analyze_average_scores(self):
        print("\n📈 Average Scores")
        print("-" * 40)
        if not self.players:
            print("No player data available.")
            return

        all_scores = []
        for player_id, player in self.players.items():
            scores = [s.score for s in player.sessions]
            if scores:
                avg_score = mean(scores)
                all_scores.extend(scores)
                print(f"Player {player_id}: {avg_score:.2f}")

        if all_scores:
            print("\n🔢 Class Summary:")
            print(f"Overall Average Score: {mean(all_scores):.2f}")
            if len(all_scores) > 1:
                print(f"Standard Deviation: {stdev(all_scores):.2f}")
            print(f"Highest Score: {max(all_scores)}")
            print(f"Lowest Score: {min(all_scores)}")
        else:
            print("No score data available.")

    def display_top_performers(self, top_n=3):
        print("\n🏆 Top Performers")
        print("-" * 40)
        player_avg = {}
        for player_id, player in self.players.items():
            scores = [s.score for s in player.sessions]
            if scores:
                player_avg[player_id] = mean(scores)

        top_players = sorted(player_avg.items(), key=lambda x: x[1], reverse=True)[:top_n]
        for rank, (pid, score) in enumerate(top_players, 1):
            print(f"{rank}. Player {pid}: {score:.2f}")

    def get_score_distribution(self):
        """
        Returns a breakdown of score ranges for the class.
        """
        bins = {"0-39": 0, "40-59": 0, "60-79": 0, "80-100": 0}
        for player in self.players.values():
            for session in player.sessions:
                score = session.score
                if score < 40:
                    bins["0-39"] += 1
                elif score < 60:
                    bins["40-59"] += 1
                elif score < 80:
                    bins["60-79"] += 1
                else:
                    bins["80-100"] += 1
        return bins

    def get_top_improvers(self):
        """
        Returns the players with the highest positive score progression.
        """
        improvements = {}
        for player_id, player in self.players.items():
            sessions = sorted(player.sessions, key=lambda s: s.session_id)
            scores = [s.score for s in sessions]
            if len(scores) >= 2:
                diff = scores[-1] - scores[0]
                if diff > 0:
                    improvements[player_id] = diff
        return sorted(improvements.items(), key=lambda x: x[1], reverse=True)

    def get_score_statistics(self):
        """
        Returns full score statistics for testing or report generation.
        """
        all_scores = [s.score for p in self.players.values() for s in p.sessions]
        if not all_scores:
            return {}

        stats = {
            "average": mean(all_scores),
            "min": min(all_scores),
            "max": max(all_scores),
        }
        if len(all_scores) > 1:
            stats["std_dev"] = stdev(all_scores)
        return stats
    def get_average_scores(self) -> dict:
        averages = {}
        for pid, player in self.players.items():
            scores = [s.score for s in player.sessions if s.score is not None]
            if scores:
                averages[pid] = sum(scores) / len(scores)
            else:
                averages[pid] = 0.0
        return averages
    def get_top_performers(self, n=3):
        """Returns the top N players with the highest average scores."""
        averages = {}
        for pid, player in self.players.items():
            scores = [s.score for s in player.sessions]
            if scores:
                averages[pid] = mean(scores)

        # Sort by score descending and return top n as list of tuples
        return sorted(averages.items(), key=lambda x: x[1], reverse=True)[:n]

