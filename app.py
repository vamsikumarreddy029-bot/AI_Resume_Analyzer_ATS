import streamlit as st
import io
from PyPDF2 import PdfReader
import docx
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI

# Load API Key
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ------------------------------------------------------
# PAGE TITLE
# ------------------------------------------------------
st.title("🧠 AI Resume Analyzer – Full ATS System (A–Z)")
st.write("Upload your resume, provide a Job Description, and get ATS Score, missing keywords, and AI improvements.")

# ------------------------------------------------------
# MODULE 1 — RESUME UPLOAD + TEXT EXTRACTION
# ------------------------------------------------------
st.header("📄 Module 1: Resume Reader (PDF / DOCX)")

uploaded_file = st.file_uploader(
    "Upload your resume:",
    type=["pdf", "docx"]
)

resume_text = ""

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

    # PDF extraction
    if uploaded_file.name.lower().endswith(".pdf"):
        st.info("PDF detected — extracting text...")
        file_bytes = uploaded_file.read()
        reader = PdfReader(io.BytesIO(file_bytes))

        for page in reader.pages:
            text = page.extract_text()
            if text:
                resume_text += text + "\n"

    # DOCX extraction
    elif uploaded_file.name.lower().endswith(".docx"):
        st.info("DOCX detected — extracting text...")
        file_bytes = uploaded_file.read()
        doc = docx.Document(io.BytesIO(file_bytes))

        for para in doc.paragraphs:
            if para.text.strip():
                resume_text += para.text + "\n"

    st.subheader("📝 Extracted Resume Text (ATS Raw View)")
    st.text_area("Resume Text", resume_text, height=350)

    st.session_state["resume_text"] = resume_text

else:
    st.warning("Please upload your resume first.")

# Stop here if no text
if "resume_text" not in st.session_state or not st.session_state["resume_text"].strip():
    st.stop()


# ------------------------------------------------------
# MODULE 2 — RESUME ANALYZER
# ------------------------------------------------------
st.header("📘 Module 2: Resume Analyzer")
text = st.session_state["resume_text"].lower()

st.success("Resume loaded. Starting analysis...")

# Skills to search
predefined_skills = [
    "python", "java", "c", "c++", "html", "css", "javascript",
    "react", "node", "sql", "mysql", "mongodb",
    "machine learning", "deep learning", "ai", "genai", "rag",
    "openai", "langchain", "chroma", "streamlit"
]

extracted_skills = [skill for skill in predefined_skills if skill in text]

st.subheader("🧠 Extracted Skills")
st.write(", ".join(extracted_skills) if extracted_skills else "No skills detected.")

# Experience
experience_keywords = ["intern", "experience", "worked", "developed", "built", "created"]
experience_lines = [line.strip() for line in text.split("\n") if any(word in line for word in experience_keywords)]

st.subheader("💼 Extracted Experience")
st.write("\n".join(experience_lines) if experience_lines else "No experience found.")

# Projects
project_keywords = ["project", "developed", "built", "implemented", "rag", "ai", "web"]
project_lines = [line.strip() for line in text.split("\n") if any(word in line for word in project_keywords)]

st.subheader("🛠 Extracted Projects")
st.write("\n".join(project_lines) if project_lines else "No projects found.")

# Summary
summary = text.split("\n")[0:5]
st.subheader("📝 Summary (Estimated)")
st.write("\n".join(summary))

# Education
edu_keywords = ["b.tech", "m.tech", "bachelor", "master", "degree", "university", "college"]
edu_lines = [line.strip() for line in text.split("\n") if any(word in line for word in edu_keywords)]

st.subheader("🎓 Extracted Education")
st.write("\n".join(edu_lines) if edu_lines else "No education found.")


# ------------------------------------------------------
# MODULE 3 — JOB DESCRIPTION READER
# ------------------------------------------------------
st.header("📄 Module 3: Job Description Reader")

jd_input = st.text_area("Paste Job Description here:", height=250)

if not jd_input.strip():
    st.warning("Please paste a Job Description to continue.")
    st.stop()

st.success("Job Description received.")


# ------------------------------------------------------
# MODULE 4 — KEYWORD MATCHER (Resume vs JD)
# ------------------------------------------------------
st.header("🔍 Module 4: Keyword Matching")

jd_text = jd_input.lower()

missing_keywords = [skill for skill in predefined_skills if skill in jd_text and skill not in extracted_skills]
matched_keywords = [skill for skill in predefined_skills if skill in extracted_skills and skill in jd_text]

st.subheader("✔ Matched Keywords")
st.write(", ".join(matched_keywords) if matched_keywords else "No matches.")

st.subheader("❌ Missing Keywords")
st.write(", ".join(missing_keywords) if missing_keywords else "No missing keywords. Great!")


# ------------------------------------------------------
# MODULE 5 — ATS SCORE CALCULATOR
# ------------------------------------------------------
st.header("📊 Module 5: ATS Score")

total_required = len([skill for skill in predefined_skills if skill in jd_text])
matched = len(matched_keywords)

ats_score = int((matched / total_required) * 100) if total_required > 0 else 0

st.metric("ATS Score", f"{ats_score} / 100")

if ats_score >= 80:
    st.success("Excellent match! Your resume is well aligned with the Job Description.")
elif ats_score >= 50:
    st.warning("Average match. Improve missing skills section.")
else:
    st.error("Low match. You need to add missing skills and rewrite your resume.")


# ------------------------------------------------------
# MODULE 6 — AI RESUME IMPROVER
# ------------------------------------------------------
st.header("🤖 Module 6: AI Resume Enhancer")

prompt = f"""
You are an expert HR + ATS system. Improve this resume and rewrite it in a professional way.
Focus on missing skills: {missing_keywords}

Resume Text:
{text}
"""

if st.button("Generate Improved Resume"):
    chat = ChatOpenAI(model="gpt-4o-mini", openai_api_key=OPENAI_API_KEY)
    response = chat.invoke(prompt)
    st.subheader("✨ Improved Resume Version:")
    st.write(response.content)
