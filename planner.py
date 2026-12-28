from pathlib import Path

def get_non_empty(prompt):
    """Ask until the user enters non-empty text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value. This field cannot be empty.")

def get_days():
    """Get a whole number of study days from 1 to 7."""
    while True:
        value = input("Study days each week (1-7): ").strip()
        try:
            days = int(value)
            if 1 <= days <= 7:
                return days
            print("Please enter a number from 1 to 7.")
        except ValueError:
            print("Invalid input. Enter a whole number, such as 5.")

def get_daily_hours():
    """Get a positive number of daily study hours."""
    while True:
        value = input("Study hours per day: ").strip()
        try:
            hours = float(value)
            if 0 < hours <= 24:
                return hours
            print("Please enter a number greater than 0 and no more than 24.")
        except ValueError:
            print("Invalid input. Enter a number, such as 2 or 1.5.")

def main():
    print("=" * 34)
    print("       MY AI STUDY PLANNER")
    print("=" * 34)

    name = get_non_empty("Your name: ")
    goal = get_non_empty("Your AI learning goal: ")
    days = get_days()
    hours = get_daily_hours()

    weekly_hours = days * hours

    print(f"\n{name}, you can study {weekly_hours:g} hours per week.")

    plan = f"""MY AI STUDY PLAN
================

Student: {name}
Learning goal: {goal}
Study days: {days}
Hours per day: {hours:g}
Weekly total: {weekly_hours:g} hours

SUGGESTED ACTIVITIES
1. Learn Python concepts
2. Practice short programs
3. Explore a Generative AI tool
4. Build one small Python project
5. Review and update GitHub
"""

    print("\n" + plan)

    output_dir = Path(__file__).resolve().parent
    plan_path = output_dir / "study_plan.txt"
    readme_path = output_dir / "README.md"

    plan_path.write_text(plan, encoding="utf-8")

    readme = f"""# My AI Study Planner

A beginner-friendly Python project created by {name}.

## Learning Goal
{goal}

## Features
- Takes the student's name and AI learning goal.
- Takes weekly study days and daily study hours.
- Calculates total weekly study hours.
- Displays and saves a personalized study plan.
- Creates this README file automatically.

## Requirements
- Python 3
- No external packages or API keys are required.

## How to Run
Open a terminal in this project folder and run:

```bash
py planner.py
```

On systems where `py` is unavailable, use:

```bash
python planner.py
```

## Output
The program creates `study_plan.txt` and `README.md` in the same folder.

## Note
This is a rule-based beginner Python program. It calculates weekly study hours
from the entered values and uses a predefined list of suggested activities.
It does not train a machine-learning model or make AI predictions.
"""
    readme_path.write_text(readme, encoding="utf-8")

    print(f"Saved: {plan_path.name}")
    print(f"Saved: {readme_path.name}")
    print("\nProject completed successfully!")

if __name__ == "__main__":
    main()
