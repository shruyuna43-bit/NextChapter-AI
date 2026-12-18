import streamlit as st
from pypdf import PdfReader
from io import BytesIO
import re
import requests

# NextChapter AI model API
API_URL = "https://repayment-upheld-bottling.ngrok-free.dev"

def extract_skills_with_ai(resume_text):
    try:
        return [
            {"skill": skill, "confidence": 1.0}
            for skills in detect_skills(resume_text).values()
            for skill in skills
        ]
        response.raise_for_status()
        result = response.json()

        extracted_skills = result.get("skills", [])

        # Create a list of approved skills
        allowed_skills = {
            skill.lower()
            for skills in SKILL_CATEGORIES.values()
            for skill in skills
        }

        # Keep only approved skills
        filtered_skills = [
            item for item in extracted_skills
            if item.get("skill", "").strip().lower() in allowed_skills
        ]

        return filtered_skills

    except requests.exceptions.RequestException as error:
        st.error(f"Could not connect to the AI model: {error}")
        return []

# ==========================================
# 1. SKILL DATABASE
# ==========================================

SKILL_CATEGORIES = {
   "Programming": [
    "python", "java", "c++", "javascript",
    "html", "css", "sql", "react",
    "machine learning", "deep learning",
    "natural language processing", "tensorflow",
    "pytorch", "flask", "django",
    "fastapi", "rest api"
    ],

    "Data & Analytics": [
        "data analysis", "excel", "power bi",
        "tableau", "pandas", "statistics"
    ],

    "Professional Skills": [
        "communication", "leadership", "teamwork",
        "problem solving", "time management"
    ],

    "Tools & Platforms": [
        "git", "github", "linux", "aws", "docker"
    ]
}


# ==========================================
# 2. SKILL DETECTION FUNCTION
# ==========================================

def detect_skills(resume_text):

    detected = {}

    text = resume_text.lower()

    for category, skills in SKILL_CATEGORIES.items():

        matched_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, text):
                matched_skills.append(skill.title())

        if matched_skills:
            detected[category] = matched_skills

    return detected


# ==========================================
# 3. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NextChapter AI",
    page_icon="🌷",
    layout="wide"
)


# ==========================================
# 4. WEBSITE DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #FFF9F0;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

h1 {
    color: #B85C45;
    font-size: 45px !important;
    font-weight: 800;
}

h2, h3 {
    color: #30302E;
}

p, label {
    color: #55534F;
    font-size: 16px;
}

div.stButton > button {
    background-color: #F47763;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.6rem 1.5rem;
    font-weight: 600;
}

div.stButton > button:hover {
    background-color: #B85C45;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. WEBSITE HEADER
# ==========================================

st.markdown("# 🌷 NextChapter AI")

st.markdown(
    "### Your future deserves a better beginning."
)

st.write(
    "An intelligent space to discover your strengths "
    "and shape your career."
)

st.markdown("---")


# ==========================================
# 6. NAVIGATION MENU
# ==========================================

page = st.radio(
    "Navigate",
    [
        "Home",
        "Resume Analyzer",
        "Job Match",
        "Learning Roadmap",
        "Interview Coach"
    ],
    horizontal=True
)

st.markdown("---")


# ==========================================
# 7. HOME PAGE
# ==========================================

if page == "Home":

    left, right = st.columns([1.5, 1])

    with left:

        st.markdown(
            "## ✨ Every great career starts somewhere."
        )

        st.write(
            "Your resume tells your story. Your skills shape "
            "your future. Let's bring them together with "
            "intelligent career insights."
        )

        name = st.text_input("What should we call you?")

        if st.button("Start My Journey"):

            if name.strip():

                st.success(
                    f"Welcome, {name}! Your next chapter starts here."
                )

            else:

                st.warning("Please enter your name first.")

    with right:

        st.markdown("## 🚀 Your Career Toolkit")

        st.info("📄 Smart Resume Analyzer")
        st.success("🎯 Job Match Intelligence")
        st.warning("🌱 Skill Gap Finder")
        st.info("🎤 Interview Preparation")

    st.markdown("---")

    st.markdown("## 💡 Explore Your Possibilities")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("### 📄 Resume Intelligence")

        st.write(
            "Discover your resume's strengths "
            "and areas to improve."
        )

    with col2:

        st.markdown("### 🎯 Career Match")

        st.write(
            "Explore how your skills align "
            "with job opportunities."
        )

    with col3:

        st.markdown("### 🌱 Skill Growth")

        st.write(
            "Find skills to develop for "
            "your career goals."
        )


# ==========================================
# 8. RESUME ANALYZER
# ==========================================

elif page == "Resume Analyzer":

    st.title("📄 Smart Resume Analyzer")

    st.write(
        "Upload your resume and discover "
        "your professional strengths."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"],
        key="resume_upload"
    )

    if uploaded_file is None:

        st.info(
            "🌷 Upload your PDF resume to begin your analysis."
        )

    else:

        st.success("Resume uploaded successfully! 🎉")

        st.write("File name:", uploaded_file.name)

        st.write(
            "File size:",
            round(uploaded_file.size / 1024, 2),
            "KB"
        )

        # ----------------------------------
        # PDF TEXT EXTRACTION
        # ----------------------------------

        try:

            pdf_bytes = uploaded_file.getvalue()

            reader = PdfReader(BytesIO(pdf_bytes))

            resume_text = ""

            for pdf_page in reader.pages:

                extracted_text = pdf_page.extract_text() or ""

                resume_text += extracted_text + "\n"

            if resume_text.strip():

                st.markdown("---")

                st.markdown("## 📝 Extracted Resume Text")

                st.text_area(
                    "Your resume content",
                    resume_text,
                    height=250
                )

                st.success(
                    "Resume text extracted successfully!"
                )

                # --------------------------
                # SKILL DETECTION
                # --------------------------

                st.markdown("---")

                st.markdown("## 🌟 Your Skill Discovery")

                detected_skills = extract_skills_with_ai(resume_text)
                st.session_state["resume_skills"] = detected_skills

                st.markdown("### ✨ Your AI-discovered skills")

                if detected_skills:

                    st.metric(
                        "Skills Discovered",
                        len(detected_skills)
                    )

                    skill_columns = st.columns(3)

                    for index, item in enumerate(detected_skills):

                        with skill_columns[index % 3]:

                            st.success(
                                f"✦ {item['skill'].title()}"
                            )

                            st.caption(
                                f"Model confidence: {item['confidence']:.1%}"
                            )

                else:

                    st.info(
                        "No skills were identified. "
                        "Try a resume with clearly listed skills."
                    )

            else:

                st.warning(
                    "No readable text found. "
                    "This PDF may contain scanned images."
                )

        except Exception as error:

            st.error(
                "We couldn't read this PDF. "
                "Please try another PDF file."
            )

            st.caption(f"Technical detail: {error}")


# ==========================================
# 9. JOB MATCH PAGE
# ==========================================

elif page == "Job Match":

    st.title("🎯 Job Match Intelligence")

    st.write(
        "Discover how well your skills match a job opportunity."
    )

    resume_skills = st.session_state.get("resume_skills", [])

    if not resume_skills:
        st.warning(
            "Please analyze your resume first so we can compare your skills."
        )

    else:
        job_description = st.text_area(
            "Paste the job description here:",
            height=180,
            placeholder="Paste the complete job description..."
        )

        if st.button("✨ Analyze Job Match"):

            if not job_description.strip():
                st.warning("Please paste a job description first.")

            else:
                with st.spinner("Analyzing job requirements..."):

                    required_skills = extract_skills_with_ai(
                        job_description
                    )

                if required_skills:

                    resume_skill_names = {
                        item["skill"].strip().lower()
                        for item in resume_skills
                    }

                    required_skill_names = {
                        item["skill"].strip().lower()
                        for item in required_skills
                    }

                    matched_skills = (
                        resume_skill_names & required_skill_names
                    )

                    missing_skills = (
                        required_skill_names - resume_skill_names
                    )
                    st.session_state["missing_skills"] = sorted(missing_skills)

                    match_score = (
                        len(matched_skills) /
                        len(required_skill_names)
                    ) * 100

                    st.markdown("### 📊 Your Job Match Results")

                    st.metric(
                        "Job Match Score",
                        f"{match_score:.1f}%"
                    )

                    st.progress(int(match_score))

                    col1, col2 = st.columns(2)

                    with col1:
                        st.success("✅ Matching Skills")

                        if matched_skills:
                            for skill in sorted(matched_skills):
                                st.write(f"✦ {skill.title()}")
                        else:
                            st.write("No matching skills found.")

                    with col2:
                        st.warning("📚 Skills to Develop")

                        if missing_skills:
                            for skill in sorted(missing_skills):
                                st.write(f"✦ {skill.title()}")
                        else:
                            st.write("No missing skills identified.")

                else:
                    st.info(
                        "The AI could not identify job skills. "
                        "Try a more detailed job description."
                    )



elif page == "Learning Roadmap":

    st.title("🌱 Your Personalised Learning Roadmap")

    st.write(
        "Turn your skill gaps into a practical learning plan."
    )

    missing_skills = st.session_state.get("missing_skills", [])

    if not missing_skills:

        st.info(
            "First, analyze your resume and complete a Job Match "
            "to generate your personalised roadmap."
        )

    else:

        st.success(
            f"We found {len(missing_skills)} skills you can work on!"
        )

        st.markdown("### 📚 Skills to Learn")

        for index, skill in enumerate(missing_skills, start=1):

            with st.expander(f"{index}. {skill.title()}"):

                st.write(f"**Learning goal:** Build a foundation in {skill.title()}.")

                st.write("**Suggested learning steps:**")
                st.write("1. Understand the basic concepts.")
                st.write("2. Follow a beginner-friendly tutorial.")
                st.write("3. Practise with a small project.")
                st.write("4. Review your work and build a portfolio example.")

        st.markdown("---")
        st.info(
            "💡 Tip: Start with one skill at a time and practise "
            "regularly before moving to the next."
        )


# ==========================================
# 10. INTERVIEW COACH
# ==========================================

elif page == "Interview Coach":

    st.title("🎤 AI Interview Coach")

    st.write(
        "Build confidence and practise answering interview questions."
    )

    topic = st.selectbox(
        "Choose an interview area:",
        [
            "General Interview",
            "Technical Interview",
            "Communication Skills",
            "Career Goals"
        ]
    )

    questions = {
        "General Interview": [
            "Tell me about yourself.",
            "What are your greatest strengths?",
            "Why should we select you for this role?"
        ],
        "Technical Interview": [
            "Explain a technical project you have worked on.",
            "How do you approach solving a difficult technical problem?",
            "Which programming language or technical tool are you most comfortable with?"
        ],
        "Communication Skills": [
            "How do you explain a complex idea to someone unfamiliar with it?",
            "How do you handle disagreements in a team?",
            "Describe a situation where good communication helped you."
        ],
        "Career Goals": [
            "Where would you like to see yourself in five years?",
            "What motivates you to learn new skills?",
            "What kind of career opportunity are you looking for?"
        ]
    }

    st.markdown("### 📝 Your Practice Question")

    if st.button("Generate Interview Question"):

        import random

        selected_question = random.choice(questions[topic])
        st.session_state["interview_question"] = selected_question
        st.session_state["interview_answer"] = ""

    if "interview_question" in st.session_state:

        st.info(st.session_state["interview_question"])

        answer = st.text_area(
            "Write your answer:",
            key="interview_answer",
            height=180,
            placeholder="Type your interview answer here..."
        )

        if st.button("Get Feedback"):

            if not answer.strip():

                st.warning("Please write an answer first.")

            else:

                word_count = len(answer.split())

                st.markdown("### 📊 Your Answer Feedback")

                st.metric("Words in your answer", word_count)

                if word_count < 20:

                    st.warning(
                        "Your answer is quite short. "
                        "Try adding more explanation and a relevant example."
                    )

                elif word_count < 60:

                    st.info(
                        "Good start! Consider adding a specific example "
                        "to make your answer stronger."
                    )

                else:

                    st.success(
                        "Good effort! Your answer has useful detail. "
                        "Review it for clarity and relevance."
                    )

                st.markdown("### 💡 Tips to Improve")

                st.write("• Answer the question directly.")
                st.write("• Include a relevant example.")
                st.write("• Organise your answer into clear points.")
                st.write("• Keep your language simple and professional.")

# ==========================================
# 11. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    "<h2 style='text-align:center; color:#B85C45;'>✨ NextChapter AI</h2>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='text-align:center; color:#30302E;'>Your journey. Your potential. Your future.</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#B85C45; font-size:17px; font-weight:bold;'>Empowering brighter futures with AI.</p>",
    unsafe_allow_html=True
)

st.markdown("---")