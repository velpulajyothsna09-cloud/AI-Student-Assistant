
import streamlit as st
from datetime import date

def show_study_planner():

    st.title("📅 Study Planner")
    st.write("Organize your studies and manage your daily tasks.")

    if "study_tasks" not in st.session_state:
        st.session_state.study_tasks = []

    st.subheader("➕ Add New Task")

    with st.form("task_form"):
        task = st.text_input("Task Name")
        subject = st.text_input("Subject")
        deadline = st.date_input("Deadline", min_value=date.today())
        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"]
        )

        submitted = st.form_submit_button("Add Task")

        if submitted:
            if task.strip() and subject.strip():
                st.session_state.study_tasks.append({
                    "task": task,
                    "subject": subject,
                    "deadline": deadline,
                    "priority": priority,
                    "completed": False
                })
                st.success("Task added successfully!")
                st.rerun()
            else:
                st.warning("Please enter both task and subject.")

    st.divider()
    st.subheader("📚 Your Study Tasks")

    tasks = st.session_state.study_tasks

    if tasks:
        completed = sum(t["completed"] for t in tasks)
        total = len(tasks)

        st.progress(completed / total)
        st.write(f"Completed: {completed} / {total} tasks")

        for i, t in enumerate(tasks):
            with st.container(border=True):
                st.write("### " + t["task"])
                st.write("Subject:", t["subject"])
                st.write("Deadline:", t["deadline"])
                st.write("Priority:", t["priority"])

                checked = st.checkbox(
                    "Completed",
                    value=t["completed"],
                    key=f"task_{i}"
                )

                st.session_state.study_tasks[i]["completed"] = checked

                if st.button("🗑️ Delete Task", key=f"delete_{i}"):
                    st.session_state.study_tasks.pop(i)
                    st.rerun()
    else:
        st.info("No tasks added yet. Create your first study task!")
