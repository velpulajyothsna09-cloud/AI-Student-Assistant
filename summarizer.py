
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)

API_KEY = os.getenv("GEMINI_API_KEY")


def show_notes_summarizer():

    st.title("📝 AI Notes Summarizer")
    st.write("Convert lengthy study notes into simple, exam-ready summaries.")

    if not API_KEY:
        st.error("Gemini API key not found. Check your .env file.")
        return

    notes = st.text_area(
        "Paste your study notes here",
        height=250
    )

    summary_type = st.selectbox(
        "Choose summary type",
        ["Short Summary", "Detailed Summary",
         "Important Key Points", "Exam-Oriented Notes"]
    )

    if st.button("✨ Summarize Notes"):
        if not notes.strip():
            st.warning("Please enter your notes first.")
            return

        try:
            client = genai.Client(api_key=API_KEY)

            prompt = f"""
            Summarize these study notes.
            Type: {summary_type}

            Use simple English, clear headings and bullet points.
            Keep all important concepts and definitions accurate.

            Notes:
            {notes}
            """

            with st.spinner("Summarizing..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.session_state.notes_summary = response.text or "No summary generated."

        except Exception as e:
            st.error(f"Summarization failed: {e}")

    if st.session_state.get("notes_summary"):
        st.divider()
        st.subheader("📚 Your Summary")
        st.markdown(st.session_state.notes_summary)

        st.download_button(
            "⬇️ Download Summary",
            data=st.session_state.notes_summary,
            file_name="study_summary.txt",
            mime="text/plain"
        )
