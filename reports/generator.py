"""Generates structured text-based performance reports.
Combines score, skill, engagement, and difficulty analyses.
Outputs a summary to the reports folder in UTF-8 format."""


import os
from datetime import datetime
from statistics import mean
from collections import Counter
from analytics.score_analyzer import ScoreAnalyzer
from analytics.skill_tracker import SkillTracker
from analytics.engagement import EngagementAnalyzer
from analytics.difficulty import DifficultyAdjuster

REPORTS_FOLDER = "reports"

def generate_performance_report(players):
    if not os.path.exists(REPORTS_FOLDER):
        os.makedirs(REPORTS_FOLDER)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"report_{timestamp}.txt"
    filepath = os.path.join(REPORTS_FOLDER, filename)

    score_analyzer = ScoreAnalyzer(players)
    skill_tracker = SkillTracker(players)
    engagement = EngagementAnalyzer(players)
    difficulty = DifficultyAdjuster(players)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("🎓 EDUCATIONAL GAME PERFORMANCE REPORT\n")
        f.write("=" * 50 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        # Overview
        total_sessions = sum(len(p.sessions) for p in players.values())
        total_players = len(players)
        all_skills = skill_tracker._get_all_possible_skills()
        f.write(f"👥 Total Players: {total_players}\n")
        f.write(f"🎮 Total Sessions: {total_sessions}\n")
        f.write(f"🧠 Total Possible Skills: {len(all_skills)}\n\n")

        # Score Summary
        f.write("📈 Score Summary\n")
        f.write("-" * 25 + "\n")
        avg_scores = score_analyzer.get_average_scores()
        for pid, avg in avg_scores.items():
            f.write(f"Player {pid}: {avg:.2f}\n")

        f.write("\n🏆 Top Performers\n")
        top_players = score_analyzer.get_top_performers()
        for rank, (pid, score) in enumerate(top_players, 1):
            f.write(f"{rank}. Player {pid}: {score:.2f}\n")

        f.write("\n📊 Score Distribution\n")
        dist = score_analyzer.get_score_distribution()
        for range_label, count in dist.items():
            f.write(f"{range_label}: {count} student(s)\n")

        # Skills
        f.write("\n🧠 Skill Mastery\n")
        f.write("-" * 25 + "\n")
        skill_counts = skill_tracker.get_skill_mastery_counts()
        for skill, count in skill_counts.most_common(5):
            f.write(f"{skill}: {count} times\n")

        skill_map = skill_tracker.get_player_skill_map()
        f.write("\n🎯 Per-Player Skills:\n")
        for pid, skills in skill_map.items():
            f.write(f"Player {pid}: {', '.join(skills) if skills else 'None'}\n")

        # Engagement
        f.write("\n👥 Engagement\n")
        f.write("-" * 25 + "\n")
        durations = engagement.get_all_durations()
        if durations:
            f.write(f"Total Sessions: {len(durations)}\n")
            f.write(f"Average Duration: {mean(durations):.2f} mins\n")
            f.write(f"Longest Session: {max(durations)} mins\n")
            f.write(f"Shortest Session: {min(durations)} mins\n")

        # Difficulty
        f.write("\n🎯 Difficulty Recommendations\n")
        f.write("-" * 25 + "\n")
        recs = difficulty.get_difficulty_recommendations()
        for pid, rec in recs.items():
            f.write(f"Player {pid}: {rec}\n")

    print(f"\n✅ Report saved to {filepath}")

