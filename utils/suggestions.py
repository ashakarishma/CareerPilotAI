def generate_suggestions(missing_skills):

    suggestions = []

    for skill in missing_skills:

        if skill == "Python":
            suggestions.append("🐍 Learn Python and build at least 2 projects.")

        elif skill == "SQL":
            suggestions.append("🗄️ Practice SQL queries and joins.")

        elif skill == "Excel":
            suggestions.append("📊 Improve Excel skills (Pivot Tables, VLOOKUP, Charts).")

        elif skill == "Power Bi":
            suggestions.append("📈 Learn Power BI and create dashboards.")

        elif skill == "Tableau":
            suggestions.append("📉 Build Tableau dashboards.")

        elif skill == "Statistics":
            suggestions.append("📚 Strengthen Statistics fundamentals.")

        elif skill == "Machine Learning":
            suggestions.append("🤖 Learn Machine Learning algorithms.")

        elif skill == "Data Analysis":
            suggestions.append("📊 Practice real-world Data Analysis projects.")

        else:
            suggestions.append(f"✅ Learn {skill}")

    return suggestions