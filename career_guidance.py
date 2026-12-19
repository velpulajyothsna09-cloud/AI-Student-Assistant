

import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)

API_KEY = os.getenv("GEMINI_API_KEY")


def show_career():

    st.title("🎯 AI Career Guidance")
    st.write("Find suitable career paths based on your skills and interests.")

    if not API_KEY:
        st.error("Gemini API key not found. Check your .env file.")
        return

    education = st.selectbox(
        "Education Level",
        ["B.Tech", "B.Sc", "BCA", "MCA", "M.Tech", "Diploma", "Other"]
    )

    branch = st.text_input("Your Branch / Specialization")

    skills = st.text_area(
        "Your Skills",
        placeholder="Example: Python, Java, HTML, Machine Learning"
    )

    interests = st.text_area(
        "Your Interests",
        placeholder="Example: AI, Web Development, Data Science"
    )

    goal = st.selectbox(
        "Career Goal",
        [
            "Software Developer",
            "AI / ML Engineer",
            "Data Scientist",
            "Web Developer",
            "Government Jobs",
            "Higher Studies",
            "Not Sure Yet"
        ]
    )

    if st.button("✨ Get Career Guidance"):

        if not branch.strip() or not skills.strip() or not interests.strip():
            st.warning("Please fill in all required details.")
            return

        prompt = f"""
        Act as a career guidance assistant.

        Education: {education}
        Branch: {branch}
        Skills: {skills}
        Interests: {interests}
        Career Goal: {goal}

        Provide:
        1. Suitable career paths.
        2. Job opportunities.
        3. Skills to learn.
        4. Step-by-step learning roadmap.
        5. Beginner-friendly project ideas.
        6. Internship preparation tips.

        Use simple English and clear headings.
        """

        try:
            client = genai.Client(api_key=API_KEY)

            with st.spinner("Generating career guidance..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            st.session_state.career_result = response.text or "No result generated."

        except Exception as e:
            st.error(f"Career guidance failed: {e}")

    if st.session_state.get("career_result"):
        st.divider()
        st.subheader("📚 Your Career Roadmap")

        st.markdown(st.session_state.career_result)

        st.download_button(
            "⬇️ Download Career Roadmap",
            data=st.session_state.career_result,
            file_name="career_roadmap.txt",
            mime="text/plain"
        )
