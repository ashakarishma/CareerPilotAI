import streamlit as st
from utils.resume_parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from data.job_skills import job_skills
from utils.ats_score import calculate_ats_score
from utils.suggestions import generate_suggestions
from utils.section_Checker import check_resume_sections
from utils.resume_rating import calculate_resume_rating
from utils.placement_predictor import predict_placement
from utils.roadmap import generate_roadmap
import matplotlib.pyplot as plt
from utils.pdf_report import generate_pdf
from utils.job_recommender import recommend_jobs
from utils.ai_review import ai_resume_review
# Page Settings
st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide"
)

# Title
st.title("🚀 CareerPilot AI")
st.subheader("AI-Powered Placement Success Predictor and Skill Gap Analyzer")

st.markdown("---")

# Resume Upload
uploaded_file = st.file_uploader(
    "📄 Upload Your Resume (PDF)",
    type=["pdf"]
)

# Target Role
role = st.selectbox(
    "🎯 Select Your Target Role",
    [
        "Data Analyst",
        "Data Scientist",
        "Machine Learning Engineer",
        "Python Developer"
    ]
)

st.markdown("---")

# Extract Resume
if uploaded_file is not None:

    st.success("✅ Resume Uploaded Successfully!")
    st.markdown("---")

    resume_text = extract_text_from_pdf(uploaded_file)
    skills = extract_skills(resume_text)
    sections = check_resume_sections(resume_text)
    required_skills = job_skills[role]
    st.subheader("📋 Resume Sections")

    for section, present in sections.items():
        if present:
            st.success(f"✅ {section}")
        else:
            st.error(f"❌ {section}")


    score, matched_skills, missing_skills = calculate_ats_score(skills,required_skills)
    suggestions = generate_suggestions(missing_skills)

    st.subheader("💡 Skills Found")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No skills detected.")
        st.markdown("---")
    st.subheader("🎯 ATS Score")
    st.progress(score/100)
    st.success(f"ATS Score: {score}%")
    rating = calculate_resume_rating(score)
    st.subheader("🏆 Resume Rating")
    st.success(rating)
    recommended_jobs = recommend_jobs(score, role)
    st.markdown("---")
    st.subheader("🎯 Placement Probability Predictor")

    cgpa = st.slider("CGPA", 0.0, 10.0, 8.0, 0.1)

    projects = st.number_input(
        "Number of Projects",
        min_value=0,
        max_value=20,
        value=2
    )

    internships = st.number_input(
        "Number of Internships",
        min_value=0,
        max_value=10,
        value=1
    )

    certifications = st.number_input(
        "Number of Certifications",
        min_value=0,
        max_value=20,
        value=2
    )
    placement_score = predict_placement(
    cgpa,
    projects,
    internships,
    certifications
)

    st.subheader("📈 Placement Probability")

    st.progress(placement_score / 100)

    st.success(f"Placement Probability: {placement_score}%")
    st.markdown("---")

    st.subheader("🛣️ AI Career Roadmap")

    roadmap = generate_roadmap(role)

    for i, step in enumerate(roadmap, start=1):
        st.write(f"✅ Step {i}: {step}")
    st.markdown("---")

    st.subheader("📄 Download Report")

    if st.button("Generate PDF Report"):

        generate_pdf(
            score,
            rating,
            matched_skills,
            missing_skills
        )

        with open("CareerPilotAI_Report.pdf", "rb") as pdf:

            st.download_button(
                "⬇ Download Report",
                pdf,
                file_name="CareerPilotAI_Report.pdf"
            )
        st.markdown("---")

    st.subheader("💼 Recommended Jobs")

    for job in recommended_jobs:
        st.success(job)
    review = ai_resume_review(
    score,
    missing_skills,
    rating
)
    st.markdown("---")

    st.subheader("🤖 AI Resume Review")

    for line in review:
        st.info(line)

   
    st.subheader("✅ Matching Skills")

    if matched_skills:
        for skill in matched_skills:
            st.success(skill)
    else:
        st.warning("No matching skills found.")

    st.subheader("❌ Missing Skills")

    if missing_skills:
        for skill in missing_skills:
            st.error(skill)
    else:
        st.success("No missing skills. Excellent!")
    st.subheader("📚 Learning Resources")

    resources = {
        "Python": "https://www.youtube.com/results?search_query=Python+Tutorial",
        "SQL": "https://www.youtube.com/results?search_query=SQL+Tutorial",
        "Excel": "https://www.youtube.com/results?search_query=Excel+Tutorial",
        "Power BI": "https://www.youtube.com/results?search_query=Power+BI+Tutorial",
        "Tableau": "https://www.youtube.com/results?search_query=Tableau+Tutorial",
        "Machine Learning": "https://www.youtube.com/results?search_query=Machine+Learning+Tutorial",
        "Statistics": "https://www.youtube.com/results?search_query=Statistics+Tutorial",
        "Pandas": "https://www.youtube.com/results?search_query=Pandas+Tutorial",
        "NumPy": "https://www.youtube.com/results?search_query=NumPy+Tutorial"
    }
    for skill in missing_skills:
        if skill in resources:
            st.write(f"📖 Learn {skill}")
            st.markdown(f"[Open Course]({resources[skill]})")


    st.subheader("🤖 AI Resume Suggestions")

    for suggestion in suggestions:
        st.info(suggestion)


    st.subheader("📄 Resume Text")

    st.text_area(
        "Extracted Resume",
        resume_text,
        height=300
    )

    if missing_skills:
        for skill in missing_skills:
            st.error(skill)
    else:
        st.success("No missing skills. Excellent!")

        st.subheader("📃 Resume Text")

        st.text_area(
            "Extracted Resume",
            resume_text,
            height=300
        )

        st.info(f"🎯 Selected Role: {role}")