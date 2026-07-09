import streamlit as st
from pypdf import PdfReader 
import os
from dotenv import load_dotenv
import google.generativeai as genai
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🤖 AI Resume Analyzer")

st.sidebar.write("""
### Features

- 📄 Upload Resume (PDF)
- 🤖 AI Powered Analysis
- 📊 ATS Score
- 💻 Technical Skill Evaluation
- 🚀 Project Suggestions
- 🎯 Interview Readiness
""")

# -----------------------------
# Main UI
# -----------------------------
st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume and receive AI-powered feedback to improve it for AI/ML internships."
)

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is None:
    st.info("👆 Upload your resume to begin analysis.")

# -----------------------------
# Resume Analysis
# -----------------------------
if uploaded_file is not None:

    st.toast("✅ Resume uploaded successfully!")

    reader = PdfReader(uploaded_file)

    resume_text = ""

    # Read every page
    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    prompt = f"""
You are a Senior AI Recruiter with 15 years of experience hiring AI Engineers, Software Engineers and Machine Learning Engineers.

Analyze the following resume for an AI Startup Internship.

Return your response in proper Markdown format.

# 📊 ATS Score
Give an ATS score out of 100.

# 👨‍💻 Technical Skills Evaluation
Evaluate the candidate's technical skills.

# ✅ Strengths

# ❌ Weaknesses
# Use Markdown.

# Use headings.

# Use bullet points.

# Use tables wherever appropriate.

# Keep the response concise and professional.

# 💻 Missing Technical Skills

# 🚀 Recommended AI Projects

# 📚 Technologies to Learn

# 🎯 Interview Readiness

# ❓ Five Interview Questions

# 📈 Top 5 Suggestions for Improvement

# 🏁 Final Verdict

Would you shortlist this candidate for an AI internship? Explain why.

Resume:

{resume_text}
"""

    try:

        with st.spinner("🤖 AI is analyzing your resume..."):

            response = model.generate_content(prompt)

        st.subheader("📋 AI Resume Analysis")

        st.markdown(response.text)

    except Exception as e:

        st.error("❌ Something went wrong while analyzing the resume.")
        st.write(e)

        if st.button("Analyze Another Resume"):
            st.rerun()

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption("Built by Prajwal using Python, Streamlit & Google Gemini")