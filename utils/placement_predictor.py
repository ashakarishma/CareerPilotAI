def predict_placement(cgpa, projects, internships, certifications):

    score = 0

    # CGPA
    if cgpa >= 9:
        score += 40
    elif cgpa >= 8:
        score += 30
    elif cgpa >= 7:
        score += 20
    else:
        score += 10

    # Projects
    score += min(projects * 10, 20)

    # Internships
    score += min(internships * 15, 30)

    # Certifications
    score += min(certifications * 5, 10)

    if score > 100:
        score = 100

    return score