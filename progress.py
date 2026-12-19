
import streamlit as st
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(BASE_DIR, "student_progress.json")


def load_progress():
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass

    return {
        "completed_topics": [],
        "quiz_scores": [],
        "aptitude_scores": []
    }


def save_progress(data):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f, indent=4)


def show_progress():

    st.title("📊 Student Progress Tracker")
    st.write("Track your learning progress and performance.")

    data = load_progress()

    st.subheader("📚 Study Progress")

    topic = st.text_input("Enter completed topic")

    if st.button("Add Completed Topic"):
        if topic.strip():
            if topic not in data["completed_topics"]:
                data["completed_topics"].append(topic.strip())
                save_progress(data)
                st.success("Topic added successfully!")
                st.rerun()
            else:
                st.warning("This topic is already added.")
        else:
            st.warning("Please enter a topic.")

    topics = data["completed_topics"]

    st.write(f"Completed Topics: {len(topics)}")

    if topics:
        for i, item in enumerate(topics):
            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"✅ {item}")

            with col2:
                if st.button("Delete", key=f"topic_{i}"):
                    topics.pop(i)
                    save_progress(data)
                    st.rerun()
    else:
        st.info("No completed topics yet.")

    st.divider()

    st.subheader("🧠 Quiz Performance")

    with st.form("quiz_score_form"):
        quiz_name = st.text_input("Quiz Name")
        quiz_score = st.number_input("Score Obtained", min_value=0, step=1)
        quiz_total = st.number_input("Total Marks", min_value=1, value=10, step=1)

        submitted = st.form_submit_button("Save Quiz Score")

        if submitted:
            if quiz_name.strip() and quiz_score <= quiz_total:
                data["quiz_scores"].append({
                    "name": quiz_name,
                    "score": quiz_score,
                    "total": quiz_total
                })
                save_progress(data)
                st.success("Quiz score saved!")
                st.rerun()
            else:
                st.warning("Enter a valid quiz name and score.")

    st.divider()

    st.subheader("🧮 Aptitude Performance")

    with st.form("aptitude_score_form"):
        aptitude_name = st.text_input("Practice Name")
        aptitude_score = st.number_input(
            "Aptitude Score",
            min_value=0,
            step=1
        )
        aptitude_total = st.number_input(
            "Total Questions",
            min_value=1,
            value=10,
            step=1
        )

        submitted = st.form_submit_button("Save Aptitude Score")

        if submitted:
            if aptitude_name.strip() and aptitude_score <= aptitude_total:
                data["aptitude_scores"].append({
                    "name": aptitude_name,
                    "score": aptitude_score,
                    "total": aptitude_total
                })
                save_progress(data)
                st.success("Aptitude score saved!")
                st.rerun()
            else:
                st.warning("Enter a valid name and score.")

    st.divider()

    st.subheader("📈 Performance Dashboard")

    all_scores = data["quiz_scores"] + data["aptitude_scores"]

    total_obtained = sum(x["score"] for x in all_scores)
    total_marks = sum(x["total"] for x in all_scores)

    percentage = (
        (total_obtained / total_marks) * 100
        if total_marks > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Completed Topics", len(topics))
    col2.metric("Tests Taken", len(all_scores))
    col3.metric("Average Score", f"{percentage:.1f}%")

    st.progress(percentage / 100)

    if all_scores:
        st.subheader("Test History")

        for item in all_scores:
            st.write(
                f"**{item['name']}** — "
                f"{item['score']}/{item['total']}"
            )
    else:
        st.info("Your test performance will appear here.")
