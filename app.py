from flask import Flask, render_template, request

app = Flask(__name__)

SKILLS = {
    "python", "java", "javascript", "html", "css",
    "react", "angular", "nodejs", "flask", "django",
    "sql", "mysql", "mongodb", "postgresql",
    "git", "github",
    "machine learning", "artificial intelligence",
    "deep learning", "data science",
    "cloud computing", "aws", "azure",
    "rest api", "apis",
    "data structures", "algorithms",
    "problem solving", "communication",
    "teamwork", "leadership", "time management"
}

def extract_skills(text):
    text = text.lower()
    found = set()

    for skill in SKILLS:
        if skill in text:
            found.add(skill)

    return found


@app.route("/", methods=["GET", "POST"])
def index():

    score = None
    status = None

    matched_skills = []
    missing_skills = []
    recommendations = []

    if request.method == "POST":

        resume = request.form["resume"]
        job = request.form["job"]

        resume_skills = extract_skills(resume)
        job_skills = extract_skills(job)

        matched_skills = list(
            resume_skills.intersection(job_skills)
        )

        missing_skills = list(
            job_skills - resume_skills
        )

        if len(job_skills) > 0:
            score = round(
                len(matched_skills) /
                len(job_skills) * 100,
                2
            )
        else:
            score = 0

        if score >= 85:
            status = "Excellent Match"
        elif score >= 70:
            status = "Good Match"
        elif score >= 50:
            status = "Average Match"
        else:
            status = "Needs Improvement"

        for skill in missing_skills:
            recommendations.append(
                f"Learn {skill.title()} to improve your chances."
            )

    return render_template(
        "index.html",
        score=score,
        status=status,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        recommendations=recommendations
    )


if __name__ == "__main__":
    app.run(debug=True)