def check_resume_sections(resume_text):

    text = resume_text.lower()

    sections = {
        "Email": "@" in text,
        "Phone": any(char.isdigit() for char in text),
        "Education": "education" in text,
        "Skills": "skills" in text,
        "Projects": "project" in text,
        "Certifications": "certification" in text or "certificate" in text,
        "Experience": "experience" in text,
        "GitHub": "github" in text,
        "LinkedIn": "linkedin" in text,
    }

    return sections