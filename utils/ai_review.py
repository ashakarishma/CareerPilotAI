def ai_resume_review(score, missing_skills, rating):

    review = []

    if score >= 80:
        review.append("✅ Excellent resume for placements.")
    elif score >= 60:
        review.append("👍 Good resume. Improve a few skills.")
    else:
        review.append("⚠️ Resume needs improvement.")

    if "Python" in missing_skills:
        review.append("• Learn Python and build at least 2 projects.")

    if "SQL" in missing_skills:
        review.append("• Practice SQL joins and queries.")

    if "Power Bi" in missing_skills:
        review.append("• Build Power BI dashboards.")

    if "Tableau" in missing_skills:
        review.append("• Create Tableau visualizations.")

    if "Statistics" in missing_skills:
        review.append("• Strengthen Statistics fundamentals.")

    review.append(f"🏆 Resume Rating : {rating}")

    return review