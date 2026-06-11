import streamlit as st
import google.generativeai as genai
import pypdf

# API Key Setup
GEMINI_API_KEY = st.sidebar.text_input("enter gemini api key:",type="password")
genai.configure(api_key=GEMINI_API_KEY)

# PDF Extraction Function
def extract_text_from_pdf(uploaded_file):
    pdf_reader = pypdf.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text

# UI Configuration
st.set_page_config(page_title="AI Resume Analyzer", layout="centered")
st.title("🚀 AI Smart Resume & Interview Prep Tool")
st.write("Upload your resume and paste the job description to check your match score!")

# Input fields
job_description = st.text_area("Paste the Job Description here:")
uploaded_file = st.file_uploader("Upload your Resume (PDF format):", type=["pdf"])

if st.button("Analyze Resume"):
    if uploaded_file is not None and job_description != "":
        with st.spinner("AI is analyzing your resume..."):
            try:
                resume_text = extract_text_from_pdf(uploaded_file)
                
                prompt = f"""
                You are an expert recruiter. Analyze this Resume against the Job Description.
                Provide:
                1. **ATS Match Score**: Percentage match.
                2. **Missing Key Skills**: List missing skills.
                3. **3 Mock Interview Questions**: Based on gaps.
                
                JD: {job_description}
                Resume: {resume_text}
                """
                
                model = genai.GenerativeModel("gemini-2.5-flash")
                response = model.generate_content(prompt)
                
                st.success("Analysis Complete!")
                st.subheader("📊 AI Evaluation Results:")
                st.write(response.text)
                
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.error("Please upload a resume and paste the job description first.")