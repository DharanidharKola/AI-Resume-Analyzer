
import streamlit as st
import requests

BACKEND_URL = st.secrets["BACKEND_URL"].rstrip("/")

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and compare it with a job description.")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

jd = st.text_area("Paste Job Description")

if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.error("Please upload your resume.")
    elif not jd.strip():
        st.error("Please enter a job description.")
    else:
        try:
            with st.spinner("Analyzing your resume..."):

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                upload_response = requests.post(
                    f"{BACKEND_URL}/upload",
                    files=files,
                    timeout=60
                )

                upload_response.raise_for_status()
                resume_text = upload_response.json()["resume_text"]

                analyze_response = requests.post(
                    f"{BACKEND_URL}/analyze",
                    json={
                        "resume_text": resume_text,
                        "job_description": jd
                    },
                    timeout=60
                )

                analyze_response.raise_for_status()
                result = analyze_response.json()

            st.subheader("📊 Match Score")
            st.success(f"{result['match_score']}%")

            st.subheader("❌ Missing Keywords")

            for keyword in result["missing_keywords"]:
                st.markdown(f"- {keyword}")

        except requests.exceptions.RequestException as e:
            st.error(f"Backend connection error: {e}")