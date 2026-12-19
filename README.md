# 🎓 AI Student Study & Placement Assistant

An AI-powered web application built with **Python and Streamlit** to
support students with learning, exam preparation, coding practice, and
placement readiness.

## 🌟 Features

### 📚 Learning & Productivity

-   **AI Chatbot:** Ask questions and receive AI-powered answers.
-   **PDF Learning:** Upload and manage study materials.
-   **Study Planner:** Organize study tasks and schedules.
-   **Quiz Generator:** Generate multiple-choice quizzes on different
    topics.
-   **Notes Summarizer:** Turn lengthy notes into concise summaries.

### 💼 Career & Placement

-   **Placement Preparation:** Prepare for placement rounds.
-   **Aptitude Practice:** Practice quantitative, logical, and verbal
    questions.
-   **Technical Interview:** Technical interview preparation section.
-   **Resume Analyzer:** Receive suggestions to improve your resume.
-   **Career Guidance:** Explore career options and learning roadmaps.

### 📈 Practice & Performance

-   **Progress Tracker:** Track learning progress and manually entered
    scores.
-   **Coding Practice:** Practice Python programming questions.

## 🛠️ Technologies Used

-   Python
-   Streamlit
-   Google Gemini API
-   HTML and CSS
-   PyPDF
-   Pandas

## 📁 Project Structure

``` text
AI Student Assistant/
├── app.py
├── chatbot.py
├── rag.py
├── study_planner.py
├── quiz_generator.py
├── summarizer.py
├── placement.py
├── aptitude.py
├── career_guidance.py
├── resume_analyzer.py
├── progress.py
├── coding_practice.py
├── style.css
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Setup and Run

### 1. Clone the repository

Replace the URL below with your GitHub repository URL:

``` bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

``` bash
cd "AI Student Assistant"
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project folder and add:

``` env
GEMINI_API_KEY=your_gemini_api_key
```

Keep this key private. **Never upload your `.env` file to GitHub.**

### 5. Run the application

``` bash
streamlit run app.py
```

The application will open in your web browser.

## 🔐 Security Notes

-   Keep API keys and credentials private.
-   Do not commit `.env` or secret configuration files.
-   Review code execution features and add suitable isolation and
    safeguards before allowing public use.

## 🚀 Deployment

This Streamlit application can be deployed using [Streamlit Community
Cloud](https://share.streamlit.io/). Configure `GEMINI_API_KEY` in the
app's deployment secrets rather than uploading a `.env` file.

## 🎯 Project Objective

To bring AI-assisted learning, study organization, practice activities,
and placement preparation together in one student-focused platform.

------------------------------------------------------------------------

**Developed as an AI-powered student learning and placement assistance
project.**
