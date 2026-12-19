
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)

API_KEY = os.getenv("GEMINI_API_KEY")


def show_placement():

    st.title("💼 Placement Preparation")
    st.write("Prepare for campus placements with AI assistance.")

    if not API_KEY:
        st.error("Gemini API key not found.")
        return

    option = st.selectbox(
        "Choose Preparation Area",
        [
            "HR Interview Questions",
            "Technical Interview Questions",
            "Self Introduction",
            "Group Discussion Topics",
            "Company Preparation",
            "Placement Tips"
        ]
    )

    details = st.text_input(
        "Enter your role, subject or company",
        placeholder="Example: Python Developer"
    )

    if st.button("Generate Preparation Material"):

        if not details.strip():
            st.warning("Please enter the details.")
            return

        prompt = f"""
        Create placement preparation material.
        Topic: {option}
        Details: {details}

        Use simple English, headings, examples and useful tips.
        Include sample answers for interview questions.
        """

        try:
            client = genai.Client(api_key=API_KEY)

            with st.spinner("Generating material..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            st.session_state.placement_result = response.text or "No response generated."

        except Exception as e:
            st.error(f"Error: {e}")

    if st.session_state.get("placement_result"):
        st.divider()
        st.subheader("📚 Preparation Material")

        st.markdown(st.session_state.placement_result)

        st.download_button(
            "Download Material",
            data=st.session_state.placement_result,
            file_name="placement_preparation.txt",
            mime="text/plain"
        )
