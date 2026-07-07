def recommend_jobs(score, role):

    jobs = {

        "Data Analyst": [
            "Junior Data Analyst",
            "Business Analyst",
            "MIS Executive",
            "Reporting Analyst",
            "Data Visualization Analyst"
        ],

        "Data Scientist": [
            "Data Scientist",
            "ML Engineer",
            "AI Engineer",
            "Research Associate",
            "Data Science Intern"
        ],

        "Machine Learning Engineer": [
            "ML Engineer",
            "AI Developer",
            "Computer Vision Engineer",
            "NLP Engineer",
            "Deep Learning Engineer"
        ],

        "Python Developer": [
            "Python Developer",
            "Backend Developer",
            "Django Developer",
            "Flask Developer",
            "Automation Engineer"
        ]

    }

    if score >= 70:
        return jobs.get(role, [])

    else:
        return [
            "Internship",
            "Trainee",
            "Entry Level Role"
        ]