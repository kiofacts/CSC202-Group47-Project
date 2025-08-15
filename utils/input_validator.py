"""Provides safe input validation for CLI operations.
Ensures user responses match expected formats or choices.
Prevents crashes from invalid input types."""


def get_valid_input(prompt, valid_options):
    while True:
        choice = input(prompt).strip()
        if choice in valid_options:
            return choice
        print("❌ Invalid input. Please try again.")
