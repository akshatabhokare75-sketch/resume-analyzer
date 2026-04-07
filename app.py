import streamlit as st
import pdfplumber
from docx import Document

st.set_page_config(page_title="AI Resume Screening System", layout="centered")

st.title("📄 AI Resume Screening System")

# Job Role Selection
role = st.selectbox(
    "🎯 Select Job Role",
    ["Web Developer", "Data Scientist"]
)

# File Upload
uploaded_file = st.file_uploader("📂 Upload your resume", type=["pdf", "docx"])

# PDF Reader
def read_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content
    return text

# DOCX Reader
def read_docx(file):
    doc = Document(file)
    return "\n".join([para.text for para in doc.paragraphs])

if uploaded_file is not None:
    st.success("✅ File uploaded successfully")

    # Read Resume
    if uploaded_file.type == "application/pdf":
        resume_text = read_pdf(uploaded_file)
    else:
        resume_text = read_docx(uploaded_file)

    resume_text = resume_text.lower()

    # Role-based skills
    if role == "Web Developer":
        skills_list = ["html", "css", "javascript", "react", "node", "sql"]
    else:
        skills_list = ["python", "machine learning", "data analysis", "pandas", "numpy", "sql"]

    # Detect skills
    found_skills = []
    for skill in skills_list:
        if skill.lower() in resume_text:
            found_skills.append(skill)

    # SCORE
    total_skills = len(skills_list)
    matched_skills = len(found_skills)
    score = (matched_skills / total_skills) * 100

    # OUTPUT SECTION
    st.subheader("🧠 Analysis Result")

    # Skills Found
    st.success("✅ Skills Found")
    if found_skills:
        st.write(", ".join(found_skills))
    else:
        st.write("No matching skills found")

    # Score Display
    st.subheader("📊 Resume Score")
    st.metric(label="Your Score", value=f"{round(score,2)} %")
    st.progress(int(score))

    # Feedback
    if score > 70:
        st.success("🔥 Excellent Resume!")
    elif score > 40:
        st.info("👍 Good, but can improve")
    else:
        st.error("❌ Needs Improvement")

    # Missing Skills
    missing_skills = []
    for skill in skills_list:
        if skill.lower() not in [s.lower() for s in found_skills]:
            missing_skills.append(skill)

    st.warning("⚠️ Skills You Should Learn")
    st.write(", ".join(missing_skills))

    # Show Resume Content (optional)
    if st.checkbox("📄 Show Resume Content"):
        st.text(resume_text[:1000])

    # Download Report
    report = f"""
AI Resume Screening Report

Role: {role}

Detected Skills: {found_skills}

Score: {round(score,2)} %

Missing Skills: {missing_skills}
"""
    st.download_button("📥 Download Report", report, file_name="resume_report.txt")