
import streamlit as st
import os
import json
from dotenv import load_dotenv
from google import genai

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)

API_KEY = os.getenv("GEMINI_API_KEY")


def show_quiz_generator():

    st.title("🧠 AI Quiz Generator")
    st.write("Generate MCQ quizzes using Gemini AI.")

    if not API_KEY:
        st.error("Gemini API key not found. Check your .env file.")
        return

    topic = st.text_input("Enter Subject or Topic")

    difficulty = st.selectbox(
        "Choose Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    number = st.selectbox(
        "Number of Questions",
        [5, 10, 15]
    )

    if st.button("Generate Quiz"):
        if not topic.strip():
            st.warning("Please enter a topic.")
            return

        client = genai.Client(api_key=API_KEY)

        prompt = f"""
        Generate {number} multiple choice questions about {topic}.
        Difficulty: {difficulty}.

        Return ONLY valid JSON in this format:
        {{
            "questions": [
                {{
                    "question": "Question text",
                    "options": ["A", "B", "C", "D"],
                    "answer": "A",
                    "explanation": "Explanation"
                }}
            ]
        }}
        The answer must exactly match one option.
        """

        try:
            with st.spinner("Generating your quiz..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                result = response.text.strip()
                result = result.replace("```json", "").replace("```", "")
                quiz = json.loads(result)

                st.session_state.quiz_data = quiz["questions"]
                st.session_state.quiz_topic = topic
                st.session_state.quiz_submitted = False
                st.rerun()

        except Exception as e:
            st.error(f"Quiz generation failed: {e}")

    if "quiz_data" in st.session_state:

        questions = st.session_state.quiz_data

        st.divider()
        st.subheader(f"Quiz: {st.session_state.quiz_topic}")

        if not st.session_state.quiz_submitted:

            answers = []

            with st.form("quiz_form"):

                for i, q in enumerate(questions):
                    st.write(f"**Q{i+1}. {q['question']}**")

                    selected = st.radio(
                        "Choose your answer:",
                        q["options"],
                        key=f"quiz_answer_{i}"
                    )

                    answers.append(selected)
                    st.divider()

                submitted = st.form_submit_button("Submit Quiz")

            if submitted:
                score = sum(
                    answers[i] == questions[i]["answer"]
                    for i in range(len(questions))
                )

                st.session_state.quiz_score = score
                st.session_state.quiz_answers = answers
                st.session_state.quiz_submitted = True
                st.rerun()

        else:
            score = st.session_state.quiz_score

            st.success(
                f"Your Score: {score}/{len(questions)}"
            )

            for i, q in enumerate(questions):
                st.write(f"**Q{i+1}. {q['question']}**")
                st.write("Your answer:", st.session_state.quiz_answers[i])
                st.write("Correct answer:", q["answer"])
                st.info(q["explanation"])

            if st.button("Generate Another Quiz"):
                del st.session_state.quiz_data
                st.session_state.quiz_submitted = False
                st.rerun()
