def calculate_ats_score(user_skills, required_skills):

    user_skills = [skill.lower() for skill in user_skills]
    required_skills = [skill.lower() for skill in required_skills]

    matched = []
    missing = []

    for skill in required_skills:
        if skill in user_skills:
            matched.append(skill.title())
        else:
            missing.append(skill.title())

    score = int((len(matched) / len(required_skills)) * 100)

    return score, matched, missing