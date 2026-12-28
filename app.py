
from flask import Flask, render_template, request, send_file
from pathlib import Path
from io import BytesIO
from datetime import date

app = Flask(__name__)

def generate_study_plan(name, goal, days, hours):
    weekly_hours = days * hours

    activities = [
        "Learn Python fundamentals",
        "Practice coding exercises",
        "Study Generative AI concepts",
        "Build a small practical project",
        "Review your learning progress",
        "Practice and revise important topics",
        "Take a weekly self-assessment"
    ]

    study_days = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    plan = []

    for i in range(days):
        plan.append({
            "day": study_days[i],
            "activity": activities[i],
            "hours": hours
        })

    return {
        "name": name,
        "goal": goal,
        "days": days,
        "hours": hours,
        "weekly_hours": weekly_hours,
        "schedule": plan,
        "date": date.today().strftime("%d %B %Y")
    }


@app.route("/", methods=["GET", "POST"])
def home():
    study_plan = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        goal = request.form.get("goal", "").strip()

        try:
            days = int(request.form.get("days", 0))
            hours = float(request.form.get("hours", 0))

            if not name or not goal:
                raise ValueError("Please complete all fields.")

            if not 1 <= days <= 7 or not 0 < hours <= 24:
                raise ValueError("Please enter valid study days and hours.")

            study_plan = generate_study_plan(
                name, goal, days, hours
            )

        except ValueError as error:
            return render_template(
                "index.html",
                error=str(error)
            )

    return render_template(
        "index.html",
        study_plan=study_plan
    )


@app.route("/download", methods=["POST"])
def download():
    name = request.form.get("name", "Student")
    goal = request.form.get("goal", "Learning")
    days = int(request.form.get("days", 5))
    hours = float(request.form.get("hours", 2))

    if not name.strip() or not goal.strip():
        return "Invalid student information", 400

    if not 1 <= days <= 7 or not 0 < hours <= 24:
        return "Invalid study schedule", 400

    plan = generate_study_plan(name, goal, days, hours)

    content = [
        "MY PERSONALIZED STUDY PLAN",
        "=" * 35,
        f"Student: {plan['name']}",
        f"Learning Goal: {plan['goal']}",
        f"Study Days: {plan['days']}",
        f"Hours Per Day: {plan['hours']:g}",
        f"Weekly Hours: {plan['weekly_hours']:g}",
        f"Date: {plan['date']}",
        "",
        "WEEKLY SCHEDULE",
        "-" * 35
    ]

    for item in plan["schedule"]:
        content.append(
            f"{item['day']}: {item['activity']} "
            f"({item['hours']:g} hours)"
        )

    file_data = BytesIO("\n".join(content).encode("utf-8"))
    file_data.seek(0)

    return send_file(
        file_data,
        as_attachment=True,
        download_name="my_study_plan.txt",
        mimetype="text/plain"
    )


if __name__ == "__main__":
    app.run(debug=True)