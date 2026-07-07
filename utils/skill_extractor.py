def extract_skills(text):

    skills_database = [
        "python",
        "sql",
        "excel",
        "tableau",
        "power bi",
        "pandas",
        "numpy",
        "machine learning",
        "deep learning",
        "data analysis",
        "statistics",
        "java",
        "c++",
        "html",
        "css",
        "javascript",
        "git",
        "github",
        "aws",
        "azure",
        "streamlit"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_database:
        if skill.lower() in text:
            found_skills.append(skill.title())

    return sorted(list(set(found_skills)))