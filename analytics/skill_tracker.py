"""Tracks skill mastery across game sessions.
Counts how often skills are mastered and maps them per player.
Supports CLI analysis and reporting."""


from collections import defaultdict, Counter

class SkillTracker:
    def __init__(self, players):
        self.players = players

    def analyze_skills(self):
        print("\n🧠 Skill Mastery Analysis")
        print("-" * 40)

        skill_counts = Counter()
        unique_skills = set()

        for player in self.players.values():
            for session in player.sessions:
                skill_counts.update(session.skills_mastered)
                unique_skills.update(session.skills_mastered)

        if not skill_counts:
            print("No skill mastery data found.")
            return

        print(f"Total Unique Skills Mastered: {len(unique_skills)}")
        print("\n📊 Most Mastered Skills:")
        for skill, count in skill_counts.most_common(5):
            print(f"{skill}: {count} times")

        print("\n🧩 Skills Never Mastered:")
        all_skills = self._get_all_possible_skills()
        never_mastered = all_skills - unique_skills
        if never_mastered:
            for skill in never_mastered:
                print(f"- {skill}")
        else:
            print("All available skills have been mastered at least once.")

    def _get_all_possible_skills(self):
        """
        Simulate or retrieve all skills from the dataset.
        For demo purposes, we assume a fixed skill set.
        """
        return set([
            "Math Basics", "Algebra", "Geometry", "Reading Comprehension",
            "Writing", "Science", "History", "Logic", "Problem Solving"
        ])

    def get_player_skill_map(self):
        """
        Returns a dictionary mapping each player to the skills they've mastered.
        """
        player_skill_map = {}
        for player_id, player in self.players.items():
            skill_set = set()
            for session in player.sessions:
                skill_set.update(session.skills_mastered)
            player_skill_map[player_id] = skill_set
        return player_skill_map

    def get_skill_mastery_counts(self):
        """
        Returns a Counter of total times each skill was mastered.
        """
        skill_counter = Counter()
        for player in self.players.values():
            for session in player.sessions:
                skill_counter.update(session.skills_mastered)
        return skill_counter
