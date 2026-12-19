
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def show_resume_analyzer():

    st.title("📄 AI Resume Analyzer")
    st.write("Upload your resume and get AI-powered feedback.")

    uploaded_file = st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file:

        try:
            reader = PdfReader(uploaded_file)
            resume_text = ""

            for page in reader.pages:
                resume_text += page.extract_text() or ""

            if not resume_text.strip():
                st.error("No readable text found. Please upload a text-based PDF.")
                return

            st.success("Resume uploaded successfully!")

            with st.expander("Preview Resume Text"):
                st.write(resume_text[:5000])

            if st.button("🔍 Analyze My Resume"):

                if not API_KEY:
                    st.error("Gemini API key is missing. Check your .env file.")
                    return

                with st.spinner("Analyzing your resume..."):

                    try:
                        client = genai.Client(api_key=API_KEY)

                        prompt = f"""
                        You are an expert resume reviewer.

                        Analyze the following student resume.

                        Provide feedback using these sections:

                        1. Overall Resume Review
                        2. Skills Identified
                        3. Strengths
                        4. Missing Skills
                        5. Areas for Improvement
                        6. Project Suggestions
                        7. Internship Readiness
                        8. Resume Improvement Tips

                        Give simple, practical and student-friendly feedback.
                        Do not invent qualifications or experience.

                        Resume:
                        {resume_text[:12000]}
                        """

                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=prompt
                        )

                        analysis = response.text

                        st.subheader("📊 Resume Analysis")
                        st.markdown(analysis)

                        st.download_button(
                            "⬇ Download Analysis",
                            data=analysis,
                            file_name="resume_analysis.txt",
                            mime="text/plain"
                        )

                    except Exception as e:
                        st.error(f"Analysis Error: {e}")

        except Exception as e:
            st.error(f"PDF Processing Error: {e}")
