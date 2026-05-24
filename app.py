import os
import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📝", layout="wide")

# Configure Gemini API from environment or Streamlit secrets
API_KEY = os.getenv("GENAI_API_KEY") or st.secrets.get("GENAI_API_KEY", "")
if not API_KEY:
    st.title("AI Resume Analyzer")
    st.error(
        "API key not found. Set the GENAI_API_KEY environment variable or add GENAI_API_KEY to Streamlit secrets."
    )
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("models/gemini-flash-latest")

st.title("AI Resume Analyzer")
st.markdown("""Analyze your uploaded PDF resume and get an ATS-style review, skill match insights, improvement tips, and recommended roles.""")

with st.sidebar:
    st.header("Resume Analyzer Controls")
    st.markdown("Use the controls below to customize your resume review.")
    target_role = st.text_input("Target job role", "Software Engineer")
    experience_level = st.selectbox("Experience level", ["Entry-level", "Mid-level", "Senior", "Executive"])
    keywords = st.text_input("Keywords to emphasize", "Python, Data Analysis, Team Leadership")
    st.write("---")
    st.markdown("**Tip:** Upload a clean PDF resume for the best extraction results.")
    st.markdown("If the resume is scanned or image-based, the analyzer may not extract all text correctly.")

uploaded_file = st.file_uploader("Upload Resume", type="pdf")

if uploaded_file is None:
    st.info("Upload a PDF resume to begin analysis.")
else:
    file_details = {
        "Filename": uploaded_file.name,
        "Type": uploaded_file.type,
        "Size": f"{uploaded_file.size / 1024:.1f} KB",
    }

    col1, col2 = st.columns([1, 2])
    with col1:
        st.subheader("File details")
        st.write(file_details)
    with col2:
        st.subheader("Resume preview")
        pdf_reader = PdfReader(uploaded_file)
        resume_text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                resume_text += page_text + "\n"

        if not resume_text.strip():
            st.warning("No text could be extracted from the uploaded PDF. Please upload a text-based PDF.")
        else:
            st.success("Resume text extracted successfully.")
            with st.expander("Show extracted resume text", expanded=False):
                st.text_area("Resume text", resume_text, height=300)

            st.write("---")
            if st.button("Analyze Resume"):
                prompt = f"""
You are an expert resume reviewer and hiring manager.
Review the following resume for a candidate applying for a {target_role} position with {experience_level} experience.
Also emphasize these keywords: {keywords}.
Provide a structured review including:
1. ATS Score out of 100
2. Detected skills and technologies
3. Missing skills or qualifications for the target role
4. Resume improvement suggestions
5. Best suited job roles and titles
6. A short summary of candidate strengths

Resume:
{resume_text}
"""
                try:
                    with st.spinner("Analyzing resume..."):
                        response = model.generate_content(prompt)

                    analysis_text = response.text
                    st.subheader("Analysis Result")
                    st.markdown(analysis_text)

                    export_name = uploaded_file.name.replace(".pdf", "") + " - resume-analysis.txt"
                    st.download_button(
                        label="Download analysis report",
                        data=analysis_text,
                        file_name=export_name,
                        mime="text/plain",
                    )
                except Exception as e:
                    st.error(f"Resume analysis failed: {e}")
                    st.stop()