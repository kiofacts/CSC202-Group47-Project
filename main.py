"""
main.py
==================
This script serves as the entry point for the Group 47 project(Educational Game Score Analyzer).

It provides a CLI for users to:
- Load educational game performance data
- Analyze scores, skills, engagement, and difficulty
- Generate performance reports

"""
import os
from utils.file_loader import list_files, load_csv, load_json
from utils.input_validator import get_valid_input
from models.player import Player
from analytics.score_analyzer import ScoreAnalyzer
from analytics.skill_tracker import SkillTracker
from analytics.engagement import EngagementAnalyzer
from reports.generator import generate_performance_report
from analytics.difficulty import DifficultyAdjuster

DATA_FOLDER = "data_files"

class EducationalGameAnalyzer:
    def __init__(self):
        self.sessions = []
        self.players = {}
        self.score_analyzer = None
        self.skill_tracker = None
        self.engagement_analyzer = None
        self.difficulty_adjuster = None

    def load_data(self):
        print("\n=== Load Game Data ===")
        file_type = get_valid_input("Choose file type (1=CSV, 2=JSON): ", ["1", "2"])
        ext = "csv" if file_type == "1" else "json"
        files = list_files(DATA_FOLDER, f".{ext}")

        if not files:
            print(f"No {ext.upper()} files found in {DATA_FOLDER}/.")
            return

        print("\nAvailable files:")
        for idx, fname in enumerate(files, 1):
            print(f"{idx}. {fname}")

        choice = int(get_valid_input("Select a file by number: ", [str(i) for i in range(1, len(files) + 1)]))
        filepath = os.path.join(DATA_FOLDER, files[choice - 1])

        if ext == "csv":
            self.sessions = load_csv(filepath)
        else:
            self.sessions = load_json(filepath)

        print(f"\n✅ Successfully Loaded {len(self.sessions)} sessions from {files[choice - 1]}")
        self._map_sessions_to_players()

    def _map_sessions_to_players(self):
        self.players.clear()
        self.score_analyzer = ScoreAnalyzer(self.players)
        self.skill_tracker = SkillTracker(self.players)
        self.engagement_analyzer = EngagementAnalyzer(self.players)
        self.difficulty_adjuster = DifficultyAdjuster(self.players)
        for session in self.sessions:
            pid = session.player_id
            if pid not in self.players:
                self.players[pid] = Player(pid)
            self.players[pid].add_session(session)

    def run(self):
        while True:
            print("\n=== MAIN MENU ===")
            print("1. 📂 Load Game Data")
            print("2.👥 Analyze Engagement")
            print("3. 📈 Analyze Scores")
            print("4. 🧠 Analyze Skill Mastery")
            print("5. 🎯 View Difficulty Recommendations")
            print("6. 📝 Generate Report")
            print("7.  ❌ Exit")
            choice = get_valid_input("Choose an option: ", [str(i) for i in range(1, 8)])
            if choice == "1":
                self.load_data()
            elif choice == "2":
                if not self.sessions:
                    print("⚠️ No data loaded. Please load data first.")
                else:
                    self.engagement_analyzer.analyze_engagement()

            elif choice == "3":
                if not self.sessions:
                    print("⚠️ No data loaded. Please load data first.")
                else:
                    self.score_analyzer.analyze_average_scores()
                    self.score_analyzer.display_top_performers()

                    print("\n📊 Score Distribution")
                    dist = self.score_analyzer.get_score_distribution()
                    for range_label, count in dist.items():
                        print(f"{range_label}: {count} student(s)")

                    print("\n🚀 Most Improved Players")
                    improvers = self.score_analyzer.get_top_improvers()
                    if improvers:
                        for rank, (pid, diff) in enumerate(improvers[:3], 1):
                            print(f"{rank}. Player {pid} improved by {diff:.2f} points")
                    else:
                        print("No improvements detected.")

            elif choice == "4":
                if not self.sessions:
                    print("⚠️ No data loaded. Please load data first.")
                else:
                    self.skill_tracker.analyze_skills()

                    print("\n🧬 Per-Player Skill Map")
                    skill_map = self.skill_tracker.get_player_skill_map()
                    for pid, skills in skill_map.items():
                        print(f"Player {pid}: {', '.join(skills) if skills else 'No skills mastered'}")

            elif choice == "5":
                if not self.sessions:
                    print("⚠️ No data loaded. Please load data first.")
                else:
                    recommendations = self.difficulty_adjuster.get_difficulty_recommendations()
                    print("\n🎯 Difficulty Recommendations:")
                    print("-" * 40)
                    for pid, suggestion in recommendations.items():
                        print(f"Player {pid}: {suggestion}")

            elif choice == "6":
                if not self.sessions:
                    print("⚠️ No data loaded. Please load data first.")
                else:
                    generate_performance_report(self.players)
            elif choice == "7":
                print("👋 Goodbye!")
                break
                    
if __name__ == "__main__":
    app = EducationalGameAnalyzer()
    app.run()

            
