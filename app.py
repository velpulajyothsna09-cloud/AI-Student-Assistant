
import streamlit as st
import os

from rag import show_rag
from chatbot import show_chatbot
from study_planner import show_study_planner
from quiz_generator import show_quiz_generator
from summarizer import show_notes_summarizer
from placement import show_placement
from aptitude import show_aptitude
from career_guidance import show_career
from progress import show_progress
from coding_practice import show_coding_practice
from resume_analyzer import show_resume_analyzer


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Student Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# LOAD CSS
def load_css():
    css_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "style.css"
    )

    if os.path.exists(css_path):
        with open(css_path, encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )


load_css()


# SIDEBAR BRANDING
st.sidebar.markdown(
    """
    <div style="text-align:center; padding:15px 5px 22px;">
        <div style="font-size:45px;">🎓</div>
        <h2 style="margin:5px 0 0; font-size:23px;">
            STUDY SPACE
        </h2>
        <p style="font-size:12px; color:#c6d9ce;">
            AI Student Assistant
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

st.sidebar.markdown("### MENU")

selected = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard",
        "AI Chatbot",
        "PDF Learning (RAG)",
        "Study Planner",
        "Quiz Generator",
        "Notes Summarizer",
        "Placement Preparation",
        "Aptitude Practice",
        "Technical Interview",
        "Resume Analyzer",
        "Career Guidance",
        "Progress Tracker",
        "Coding Practice"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    <div style="
        background:#285b49;
        padding:15px;
        border-radius:12px;
        text-align:center;
    ">
        <p style="font-size:13px; margin:0;">
            🌱 Keep learning.
        </p>
        <p style="font-size:12px; color:#d5e9dc; margin:5px 0 0;">
            Small steps lead to big achievements.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# DASHBOARD
if selected == "Dashboard":

    st.markdown(
        """
        <div class="hero-banner">
            <h1>Welcome to Your Study Space ✨</h1>
            <p>
                Your personal AI companion for learning,
                practicing and preparing for your future.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("Explore Your Workspace")
    st.write("Everything you need to learn, grow and get placement-ready.")

    st.markdown("### 📚 Learning & Productivity")

    learning_features = [
        ("🤖", "AI Chatbot", "Ask questions and learn with AI."),
        ("📚", "PDF Learning", "Upload and manage study materials."),
        ("📅", "Study Planner", "Organize your learning schedule."),
        ("📝", "Quiz Generator", "Generate quizzes and test knowledge."),
        ("📄", "Notes Summarizer", "Convert notes into clear summaries.")
    ]

    cols = st.columns(3)

    for i, (icon, title, desc) in enumerate(learning_features):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("### 💼 Career & Placement")

    career_features = [
        ("🎯", "Placement Preparation", "Prepare for placement rounds."),
        ("🧮", "Aptitude Practice", "Improve logical and numerical skills."),
        ("💬", "Technical Interview", "Practice technical questions."),
        ("📋", "Resume Analyzer", "Get feedback on your resume."),
        ("🧭", "Career Guidance", "Explore career paths and roadmaps.")
    ]

    cols = st.columns(3)

    for i, (icon, title, desc) in enumerate(career_features):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("### 📈 Practice & Performance")

    practice_features = [
        ("📊", "Progress Tracker", "Monitor your learning progress."),
        ("💻", "Coding Practice", "Solve programming challenges.")
    ]

    cols = st.columns(3)

    for i, (icon, title, desc) in enumerate(practice_features):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.divider()

    st.markdown(
        """
        <div style="
            text-align:center;
            padding:20px;
            color:#77877e;
            font-size:13px;
        ">
            Made for learners who want to grow 🌿
            <br>
            AI Student Study & Placement Assistant
        </div>
        """,
        unsafe_allow_html=True
    )


# FEATURE PAGES
elif selected == "AI Chatbot":
    show_chatbot()

elif selected == "PDF Learning (RAG)":
    show_rag()

elif selected == "Study Planner":
    show_study_planner()

elif selected == "Quiz Generator":
    show_quiz_generator()

elif selected == "Notes Summarizer":
    show_notes_summarizer()

elif selected == "Placement Preparation":
    show_placement()

elif selected == "Aptitude Practice":
    show_aptitude()

elif selected == "Technical Interview":
    st.title("🎯 Technical Interview")
    st.info("Technical Interview feature is coming soon!")

elif selected == "Resume Analyzer":
    show_resume_analyzer()

elif selected == "Career Guidance":
    show_career()

elif selected == "Progress Tracker":
    show_progress()

elif selected == "Coding Practice":
    show_coding_practice()
