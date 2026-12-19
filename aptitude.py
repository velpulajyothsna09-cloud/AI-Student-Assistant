
import streamlit as st
import os
import json
from dotenv import load_dotenv
from google import genai

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)

API_KEY = os.getenv("GEMINI_API_KEY")


def show_aptitude():

    st.title("🧮 Aptitude Practice")
    st.write("Practice aptitude questions and improve your placement skills.")

    if not API_KEY:
        st.error("Gemini API key not found. Check your .env file.")
        return

    category = st.selectbox(
        "Select Category",
        ["Quantitative Aptitude", "Logical Reasoning", "Verbal Ability"]
    )

    difficulty = st.selectbox(
        "Select Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    number = st.selectbox(
        "Number of Questions",
        [5, 10]
    )

    if st.button("Generate Questions"):

        prompt = f"""
        Generate {number} multiple choice aptitude questions.

        Category: {category}
        Difficulty: {difficulty}

        Return ONLY valid JSON:
        {{
            "questions": [
                {{
                    "question": "Question text",
                    "options": ["Option A", "Option B", "Option C", "Option D"],
                    "answer": "Option A",
                    "explanation": "Explain the answer"
                }}
            ]
        }}

        The answer must exactly match one of the options.
        """

        try:
            client = genai.Client(api_key=API_KEY)

            with st.spinner("Generating questions..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            result = response.text.strip()
            result = result.replace("```json", "").replace("```", "")
            quiz = json.loads(result)

            st.session_state.aptitude_questions = quiz["questions"]
            st.session_state.aptitude_category = category
            st.session_state.aptitude_submitted = False
            st.rerun()

        except Exception as e:
            st.error(f"Question generation failed: {e}")

    if "aptitude_questions" in st.session_state:

        questions = st.session_state.aptitude_questions

        st.divider()
        st.subheader(st.session_state.aptitude_category)

        if not st.session_state.aptitude_submitted:

            answers = []

            with st.form("aptitude_form"):

                for i, q in enumerate(questions):

                    st.write(f"**Q{i+1}. {q['question']}**")

                    selected = st.radio(
                        "Choose your answer",
                        q["options"],
                        key=f"aptitude_{i}"
                    )

                    answers.append(selected)
                    st.divider()

                submitted = st.form_submit_button("Submit Answers")

            if submitted:

                score = sum(
                    answers[i] == questions[i]["answer"]
                    for i in range(len(questions))
                )

                st.session_state.aptitude_score = score
                st.session_state.aptitude_answers = answers
                st.session_state.aptitude_submitted = True

                st.rerun()

        else:

            score = st.session_state.aptitude_score

            st.success(f"Your Score: {score}/{len(questions)}")

            for i, q in enumerate(questions):

                st.write(f"**Q{i+1}. {q['question']}**")
                st.write("Your Answer:", st.session_state.aptitude_answers[i])
                st.write("Correct Answer:", q["answer"])
                st.info(q["explanation"])

            if st.button("Practice Again"):
                del st.session_state.aptitude_questions
                st.session_state.aptitude_submitted = False
                st.rerun()
