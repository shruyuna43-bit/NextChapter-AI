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
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

:root {
  --ink: #17143d;
  --muted: #66647a;
  --pink: #f04478;
  --purple: #7138d5;
  --cream: #fffaf5;
}
.stApp {
  background:
    radial-gradient(circle at 88% 7%, rgba(255, 209, 225, .38), transparent 24rem),
    linear-gradient(135deg, #fffaf5 0%, #fffdfb 55%, #f8f3ff 100%);
  color: var(--ink);
  font-family: 'DM Sans', sans-serif;
}
.main .block-container {
  max-width: 1380px;
  padding: 1.7rem 3.2rem 3rem;
}
h1, h2, h3, p, label { font-family: 'DM Sans', sans-serif; }
h1 {
  color: var(--ink);
  font-family: 'Manrope', sans-serif;
  font-size: 2.65rem !important;
  font-weight: 800 !important;
  letter-spacing: -1.5px;
}
h2, h3 { color: var(--ink); font-weight: 750 !important; }
p, label, .stMarkdown { color: #56546b; }
.hero-wrap {
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(119, 75, 190, .10);
  border-radius: 28px;
  padding: 2.3rem 2.4rem;
  margin: .3rem 0 1.4rem;
  background: linear-gradient(115deg, rgba(255,255,255,.97), rgba(255,244,249,.95) 57%, rgba(242,235,255,.96));
  box-shadow: 0 14px 40px rgba(69, 43, 103, .07);
}
.hero-kicker {
  color: #7a42c8;
  text-transform: uppercase;
  letter-spacing: 2px;
  font-size: .78rem;
  font-weight: 800;
  margin-bottom: .8rem;
}
.hero-title {
  color: #17143d;
  font-family: 'Manrope', sans-serif;
  font-size: clamp(2.2rem, 4vw, 3.65rem);
  font-weight: 800;
  line-height: 1.08;
  letter-spacing: -2px;
  max-width: 780px;
}
.hero-title span {
  background: linear-gradient(90deg, #6734cf, #ee397a);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
.hero-subtitle {
  color: #5f5b70;
  font-size: 1.08rem;
  line-height: 1.7;
  margin-top: 1rem;
  max-width: 690px;
}
.hero-art {
  float: right;
  margin: -1.3rem 1rem 0 1.5rem;
  font-size: 6.5rem;
  line-height: 1.3;
  filter: drop-shadow(0 12px 12px rgba(103,52,207,.15));
}
.section-card {
  background: rgba(255,255,255,.86);
  border: 1px solid rgba(112, 83, 155, .12);
  border-radius: 22px;
  padding: 1.35rem 1.45rem;
  box-shadow: 0 8px 26px rgba(54, 37, 86, .045);
  min-height: 100%;
}
.tool-card {
  border-radius: 15px;
  padding: .9rem 1rem;
  margin: .65rem 0;
  font-weight: 700;
  color: #29234e;
  border: 1px solid rgba(100, 70, 160, .06);
}
.tool-blue { background: linear-gradient(100deg,#e8f3ff,#f2f5ff); }
.tool-green { background: linear-gradient(100deg,#e9fbf2,#f4fff9); }
.tool-gold { background: linear-gradient(100deg,#fff4df,#fffaf0); }
.tool-purple { background: linear-gradient(100deg,#f1eaff,#faf6ff); }
.feature-card {
  background: rgba(255,255,255,.9);
  border: 1px solid rgba(112, 83, 155, .12);
  border-radius: 19px;
  padding: 1.1rem 1.15rem;
  min-height: 150px;
  box-shadow: 0 8px 24px rgba(54, 37, 86, .04);
}
.feature-card h3 { font-size: 1.05rem; margin-bottom: .45rem; }
.feature-card p { font-size: .92rem; line-height: 1.55; margin-bottom: 0; }
.banner-card {
  background: linear-gradient(100deg,#f4e8ff,#ffeaf2);
  border: 1px solid rgba(136, 78, 195, .08);
  border-radius: 18px;
  padding: 1.1rem 1.3rem;
  margin-top: 1rem;
}
div.stButton > button {
  background: linear-gradient(95deg, #f04478, #873bd1);
  color: white;
  border: 0;
  border-radius: 999px;
  padding: .65rem 1.45rem;
  font-weight: 700;
  box-shadow: 0 7px 16px rgba(190, 57, 135, .18);
  transition: transform .18s ease, box-shadow .18s ease;
}
div.stButton > button:hover {
  color: white;
  transform: translateY(-2px);
  box-shadow: 0 10px 20px rgba(190, 57, 135, .23);
}
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stFileUploader"] section {
  border-radius: 13px;
  border-color: #e4dced;
  background: rgba(255,255,255,.9);
}
div[role="radiogroup"] {
  gap: .45rem;
}
div[role="radiogroup"] label {
  background: rgba(255,255,255,.82);
  border: 1px solid #eee7f5;
  border-radius: 999px;
  padding: .42rem .8rem;
}
hr { border-color: rgba(109, 87, 145, .14); }
footer {visibility: hidden;}
@media (max-width: 850px) {
  .main .block-container { padding: 1rem 1rem 2rem; }
  .hero-wrap { padding: 1.5rem; }
  .hero-art { display: none; }
  .hero-title { font-size: 2.25rem; }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. WEBSITE HEADER
# ==========================================

st.markdown("""
<div class="hero-wrap">
  <div class="hero-art">🎓✨</div>
  <div class="hero-kicker">Discover • Learn • Grow</div>
  <div class="hero-title">Your future deserves a<br><span>better beginning.</span></div>
  <div class="hero-subtitle">
    An intelligent space to discover your strengths, understand your opportunities,
    and shape your career with confidence.
  </div>
</div>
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

    left, right = st.columns([1.45, 1], gap="large")

    with left:
        st.markdown("""
        <div class="section-card">
          <div class="hero-kicker">YOUR NEXT CHAPTER STARTS HERE</div>
          <h2 style="font-size:1.8rem; margin-bottom:.45rem;">✨ Every great career starts somewhere.</h2>
          <p style="line-height:1.65;">
            Your resume tells your story. Your skills shape your future.
            Bring them together with thoughtful, AI-powered career insights.
          </p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        name = st.text_input("What should we call you?", placeholder="Enter your name...")
        if st.button("🚀 Start My Journey"):
            if name.strip():
                st.success(f"Welcome, {name}! Your next chapter starts here.")
            else:
                st.warning("Please enter your name first.")

        st.markdown("""
        <div class="banner-card">
          <div style="font-size:1.15rem;font-weight:800;color:#382064;">∞ &nbsp; Explore. Learn. Grow.</div>
          <div style="color:#655477;margin-top:.25rem;">Because your next chapter is just beginning...</div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="section-card">
          <h2 style="font-size:1.65rem;margin:0 0 .8rem;">🚀 Your Career Toolkit</h2>
          <div class="tool-card tool-blue">📄 &nbsp; Smart Resume Analyzer</div>
          <div class="tool-card tool-green">🎯 &nbsp; Job Match Intelligence</div>
          <div class="tool-card tool-gold">🌱 &nbsp; Skill Gap Finder</div>
          <div class="tool-card tool-purple">🎤 &nbsp; Interview Preparation</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## 💡 Explore Your Possibilities")
    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown("""
        <div class="feature-card">
          <h3>📄 Resume Intelligence</h3>
          <p>Discover your resume's strengths and identify areas to improve.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
          <h3>🎯 Career Match</h3>
          <p>Explore how your skills align with job opportunities and requirements.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
          <h3>🌱 Skill Growth</h3>
          <p>Find skills to develop and create a clearer path toward your goals.</p>
        </div>
        """, unsafe_allow_html=True)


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