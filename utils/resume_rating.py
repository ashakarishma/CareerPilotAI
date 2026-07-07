def calculate_resume_rating(score):

    if score >= 90:
        return "A+ ⭐⭐⭐⭐⭐"

    elif score >= 80:
        return "A ⭐⭐⭐⭐"

    elif score >= 70:
        return "B+ ⭐⭐⭐"

    elif score >= 60:
        return "B ⭐⭐"

    elif score >= 40:
        return "C ⭐"

    else:
        return "Needs Improvement ❌"