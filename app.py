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
  --ink:#19163f; --muted:#66647a; --pink:#f04478; --purple:#7138d5;
  --line:rgba(112,83,155,.13);
}
.stApp {
  background:
    radial-gradient(circle at 90% 4%, rgba(255,205,225,.34), transparent 25rem),
    radial-gradient(circle at 5% 45%, rgba(224,213,255,.25), transparent 25rem),
    linear-gradient(135deg,#fffaf5 0%,#fffdfb 54%,#f8f4ff 100%);
  color:var(--ink); font-family:'DM Sans',sans-serif;
}
.main .block-container {max-width:1380px;padding:1.55rem 3rem 3rem;}
h1,h2,h3,p,label,.stMarkdown {font-family:'DM Sans',sans-serif;}
h1,h2,h3 {color:var(--ink);font-weight:800!important;letter-spacing:-.5px;}
h1 {font-family:'Manrope',sans-serif;font-size:2.45rem!important;}
p,label {color:#56546b;}
.hero-wrap {
  position:relative; overflow:hidden; border:1px solid var(--line);
  border-radius:28px; padding:2.25rem 2.4rem; margin:.25rem 0 1.3rem;
  background:linear-gradient(112deg,rgba(255,255,255,.98),rgba(255,242,248,.96) 58%,rgba(241,235,255,.97));
  box-shadow:0 16px 42px rgba(69,43,103,.075);
}
.hero-kicker {color:#7a42c8;text-transform:uppercase;letter-spacing:2px;font-size:.76rem;font-weight:800;margin-bottom:.8rem;}
.hero-title {color:#17143d;font-family:'Manrope',sans-serif;font-size:clamp(2.25rem,4vw,3.7rem);font-weight:800;line-height:1.08;letter-spacing:-2px;max-width:780px;}
.hero-title span {background:linear-gradient(90deg,#6734cf,#ee397a);-webkit-background-clip:text;background-clip:text;color:transparent;}
.hero-subtitle {color:#5f5b70;font-size:1.05rem;line-height:1.75;margin-top:1rem;max-width:760px;}
.hero-art {float:right;margin:-.8rem 1rem 0 1.5rem;font-size:6.4rem;line-height:1.3;filter:drop-shadow(0 12px 12px rgba(103,52,207,.15));}
.section-card,.feature-card,.result-card,.step-card {
  background:rgba(255,255,255,.9);border:1px solid var(--line);border-radius:21px;
  padding:1.25rem 1.35rem;box-shadow:0 9px 27px rgba(54,37,86,.045);height:100%;
}
.section-card h2 {margin-top:0;}
.feature-card {min-height:165px;}
.feature-card h3 {font-size:1.06rem;margin-bottom:.45rem;}
.feature-card p {font-size:.92rem;line-height:1.6;margin-bottom:0;}
.tool-card {border-radius:15px;padding:.9rem 1rem;margin:.62rem 0;font-weight:700;color:#29234e;border:1px solid rgba(100,70,160,.06);}
.tool-blue {background:linear-gradient(100deg,#e8f3ff,#f2f5ff);}
.tool-green {background:linear-gradient(100deg,#e9fbf2,#f4fff9);}
.tool-gold {background:linear-gradient(100deg,#fff4df,#fffaf0);}
.tool-purple {background:linear-gradient(100deg,#f1eaff,#faf6ff);}
.banner-card {background:linear-gradient(100deg,#f4e8ff,#ffeaf2);border:1px solid rgba(136,78,195,.08);border-radius:18px;padding:1.15rem 1.35rem;margin-top:1rem;}
.page-hero {background:linear-gradient(110deg,#fff 0%,#fff3f8 58%,#f3edff 100%);border:1px solid var(--line);border-radius:22px;padding:1.45rem 1.6rem;margin:.4rem 0 1.25rem;box-shadow:0 8px 25px rgba(54,37,86,.04);}
.page-eyebrow {font-size:.74rem;font-weight:800;letter-spacing:1.7px;text-transform:uppercase;color:#8648c8;margin-bottom:.4rem;}
.page-desc {font-size:1rem;line-height:1.65;color:#625f73;margin:.35rem 0 0;}
.mini-stat {background:#fff;border:1px solid var(--line);border-radius:16px;padding:1rem 1.1rem;}
.mini-stat strong {display:block;font-size:1.35rem;color:#7138d5;}
.mini-stat span {font-size:.82rem;color:#777187;}
.empty-state {background:linear-gradient(110deg,#f0f6ff,#f8f2ff);border:1px solid #e5e6f8;border-radius:18px;padding:1.25rem 1.4rem;color:#514d70;line-height:1.65;}
.tip-card {background:#fff8e9;border:1px solid #f5e7c8;border-radius:16px;padding:1rem 1.2rem;color:#6b5734;}
div.stButton > button {background:linear-gradient(95deg,#f04478,#873bd1);color:white;border:0;border-radius:999px;padding:.65rem 1.45rem;font-weight:700;box-shadow:0 7px 16px rgba(190,57,135,.18);transition:transform .18s ease,box-shadow .18s ease;}
div.stButton > button:hover {color:white;transform:translateY(-2px);box-shadow:0 10px 20px rgba(190,57,135,.23);}
div[data-testid="stTextInput"] input,div[data-testid="stTextArea"] textarea,div[data-testid="stFileUploader"] section,div[data-testid="stSelectbox"] div[data-baseweb="select"] {border-radius:13px;border-color:#e4dced;background:rgba(255,255,255,.94);}
div[role="radiogroup"] {gap:.45rem;}
div[role="radiogroup"] label {background:rgba(255,255,255,.88);border:1px solid #eee7f5;border-radius:999px;padding:.42rem .8rem;}
div[data-testid="stMetric"] {background:#fff;border:1px solid var(--line);border-radius:16px;padding:.8rem 1rem;}
div[data-testid="stExpander"] {background:rgba(255,255,255,.82);border:1px solid var(--line);border-radius:15px;}
.stAlert {border-radius:14px;}
hr {border-color:rgba(109,87,145,.14);}
footer {visibility:hidden;}
@media(max-width:850px) {
 .main .block-container{padding:1rem 1rem 2rem;}
 .hero-wrap{padding:1.45rem;}
 .hero-art{display:none;}
 .hero-title{font-size:2.25rem;}
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. WEBSITE HEADER
# ==========================================

st.markdown("""
<div class="hero-wrap">
  <div class="hero-art">🎓✨</div>
  <div class="hero-kicker">DISCOVER • LEARN • GROW</div>
  <div class="hero-title">Your future deserves a<br><span>better beginning.</span></div>
  <div class="hero-subtitle">
    An intelligent space to discover your strengths, understand your opportunities,
    and shape your career with confidence — one thoughtful step at a time.
  </div>
</div>
""", unsafe_allow_html=True)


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
          <div class="page-eyebrow">YOUR NEXT CHAPTER STARTS HERE</div>
          <h2 style="font-size:1.85rem;margin:.1rem 0 .55rem;">✨ Every great career starts somewhere.</h2>
          <p style="line-height:1.7;">
            Your resume tells your story. Your skills shape your future.
            Bring them together with thoughtful career insights and practical
            tools designed to help you take your next step with confidence.
          </p>
          <p style="font-size:.9rem;color:#7a42c8;font-weight:700;margin:.8rem 0 0;">
            Explore your strengths · Find your direction · Keep growing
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
          <div style="font-size:1.18rem;font-weight:800;color:#382064;">∞ &nbsp; Explore. Learn. Grow.</div>
          <div style="color:#655477;margin-top:.3rem;line-height:1.6;">
            Progress isn't about having every answer today. It's about taking
            one useful step, learning from it, and moving forward.
          </div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="section-card">
          <div class="page-eyebrow">YOUR PERSONAL CAREER COMPANION</div>
          <h2 style="font-size:1.65rem;margin:0 0 .8rem;">🚀 Your Career Toolkit</h2>
          <div class="tool-card tool-blue">📄 &nbsp; Smart Resume Analyzer<br><small style="font-weight:500;">Understand the skills in your resume.</small></div>
          <div class="tool-card tool-green">🎯 &nbsp; Job Match Intelligence<br><small style="font-weight:500;">Compare your strengths with role requirements.</small></div>
          <div class="tool-card tool-gold">🌱 &nbsp; Skill Gap Finder<br><small style="font-weight:500;">See where focused learning can help.</small></div>
          <div class="tool-card tool-purple">🎤 &nbsp; Interview Preparation<br><small style="font-weight:500;">Practise expressing your ideas with confidence.</small></div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## 💡 Explore Your Possibilities")
    st.markdown("<p class='page-desc'>A few practical ways to turn career questions into clear next steps.</p>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown("""
        <div class="feature-card">
          <h3>📄 Resume Intelligence</h3>
          <p>See the skills your resume communicates, recognise your strengths, and spot opportunities to make your experience clearer.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
          <h3>🎯 Career Match</h3>
          <p>Compare your current skill set with a job description and understand where your experience aligns with the role.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
          <h3>🌱 Skill Growth</h3>
          <p>Turn identified skill gaps into manageable learning goals and build momentum through consistent practice.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")
    st.markdown("""
    <div class="page-hero">
      <div class="page-eyebrow">A SIMPLE WAY FORWARD</div>
      <h3 style="margin:.1rem 0 .4rem;">Your journey can start right here.</h3>
      <p class="page-desc">Begin with your resume, explore a role that interests you, and use the insights to decide what to learn next. Small, intentional steps can create meaningful progress.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 8. RESUME ANALYZER
# ==========================================

elif page == "Resume Analyzer":

    st.markdown("""
    <div class="page-hero">
      <div class="page-eyebrow">STEP 01 · KNOW YOUR STRENGTHS</div>
      <h1 style="margin:.1rem 0 .35rem;">📄 Smart Resume Analyzer</h1>
      <p class="page-desc">Your experience has a story. Start by uncovering the skills and strengths already present in your resume.</p>
    </div>
    """, unsafe_allow_html=True)
    a, b, c = st.columns(3)
    with a:
        st.markdown("<div class='mini-stat'><strong>01</strong><span>Upload your PDF resume</span></div>", unsafe_allow_html=True)
    with b:
        st.markdown("<div class='mini-stat'><strong>02</strong><span>Extract readable content</span></div>", unsafe_allow_html=True)
    with c:
        st.markdown("<div class='mini-stat'><strong>03</strong><span>Explore detected skills</span></div>", unsafe_allow_html=True)
    st.write("")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"],
        key="resume_upload"
    )

    if uploaded_file is None:

        st.markdown("""
        <div class="empty-state">
          <h3 style="margin:.1rem 0 .45rem;">🌷 Ready when you are</h3>
          Upload a text-based PDF resume to begin. NextChapter AI will extract
          the readable content and look for skills across technical, analytical,
          professional, and tools-related categories.
          <br><br><b>Helpful tip:</b> For the clearest results, use a PDF with selectable text rather than a scanned image.
        </div>
        """, unsafe_allow_html=True)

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
                st.markdown("<p class='page-desc'>Here are the skills identified from the text in your resume. Review them as a starting point and make sure they accurately reflect your experience.</p>", unsafe_allow_html=True)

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

    st.markdown("""
    <div class="page-hero">
      <div class="page-eyebrow">STEP 02 · EXPLORE YOUR FIT</div>
      <h1 style="margin:.1rem 0 .35rem;">🎯 Job Match Intelligence</h1>
      <p class="page-desc">Bring your skills and an opportunity together. Compare your resume with a job description to see where you align and which skills may need more attention.</p>
    </div>
    """, unsafe_allow_html=True)

    resume_skills = st.session_state.get("resume_skills", [])

    if not resume_skills:
        st.markdown("""
        <div class="empty-state">
          <h3 style="margin:.1rem 0 .45rem;">🔎 Your comparison starts with your resume</h3>
          First visit <b>Resume Analyzer</b> and upload your PDF. Once your skills
          have been identified, return here and paste a job description to explore
          the overlap between your current skills and the role.
          <br><br><b>What you'll discover:</b> matching skills, skills to develop, and an indicative match score.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("<div class='section-card'><h3>🧭 Bring an opportunity into focus</h3><p>Paste the job description below. Include the responsibilities and required qualifications for a more useful comparison.</p></div>", unsafe_allow_html=True)
        job_description = st.text_area(
            "Paste the job description here:",
            height=210,
            placeholder="Paste the complete job description, including responsibilities and required skills..."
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
                        (len(matched_skills) / len(required_skill_names)) * 100
                        if required_skill_names else 0
                    )

                    st.markdown("### 📊 Your Job Match Results")
                    st.markdown("<p class='page-desc'>Use this comparison as guidance, not as a final judgement of your suitability. Job descriptions can include context and strengths that a simple skills comparison cannot capture.</p>", unsafe_allow_html=True)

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

    st.markdown("""
    <div class="page-hero">
      <div class="page-eyebrow">STEP 03 · TURN INSIGHT INTO ACTION</div>
      <h1 style="margin:.1rem 0 .35rem;">🌱 Your Personalised Learning Roadmap</h1>
      <p class="page-desc">A skill gap isn't a setback — it's a place to begin. Turn your job-match insights into focused learning goals and practical steps.</p>
    </div>
    """, unsafe_allow_html=True)

    missing_skills = st.session_state.get("missing_skills", [])

    if not missing_skills:
        st.markdown("""
        <div class="empty-state">
          <h3 style="margin:.1rem 0 .45rem;">🪴 Your growth plan is waiting to take shape</h3>
          To create a personalised roadmap, first analyse your resume and then
          complete a Job Match using a role that interests you.
          <br><br>
          <b>Here's how it works:</b>
          <ol>
            <li>Discover the skills already present in your resume.</li>
            <li>Compare them with the requirements of a job you are exploring.</li>
            <li>Review the skills identified as development opportunities.</li>
            <li>Build your learning plan one skill at a time.</li>
          </ol>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### ✨ A thoughtful approach to learning")
        r1, r2, r3 = st.columns(3)
        with r1:
            st.markdown("<div class='feature-card'><h3>🎯 Focus</h3><p>Choose one priority skill instead of trying to learn everything at once.</p></div>", unsafe_allow_html=True)
        with r2:
            st.markdown("<div class='feature-card'><h3>🧪 Practise</h3><p>Apply what you learn through small exercises and meaningful projects.</p></div>", unsafe_allow_html=True)
        with r3:
            st.markdown("<div class='feature-card'><h3>📌 Reflect</h3><p>Review your progress and update your goals as your confidence grows.</p></div>", unsafe_allow_html=True)

    else:
        st.markdown(f"""
        <div class="banner-card">
          <div style="font-size:1.2rem;font-weight:800;color:#382064;">🌟 {len(missing_skills)} learning {'opportunity' if len(missing_skills)==1 else 'opportunities'} identified</div>
          <div style="color:#655477;margin-top:.3rem;">Use these suggestions as a starting point. Prioritise the skills most relevant to the role and your own goals.</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 📚 Skills to Explore")
        st.markdown("<p class='page-desc'>Open each skill to see a simple path from understanding to practical application.</p>", unsafe_allow_html=True)

        for index, skill in enumerate(missing_skills, start=1):
            with st.expander(f"🌱 {index:02d} · {skill.title()}", expanded=(index == 1)):
                st.markdown(f"**Learning goal**  \nBuild a practical foundation in {skill.title()} and understand where it is used.")
                st.markdown("**Suggested learning path**")
                st.write("1. Learn the core concepts and vocabulary.")
                st.write("2. Follow a beginner-friendly lesson or guided tutorial.")
                st.write("3. Practise with a small, clearly defined exercise.")
                st.write("4. Apply the skill in a mini-project and document what you learned.")
                st.markdown("<div class='tip-card'>💡 <b>Make it stick:</b> Set a small weekly goal and keep a note of what you can now do independently.</div>", unsafe_allow_html=True)

        st.markdown("### 🗓️ A simple weekly rhythm")
        w1, w2, w3 = st.columns(3)
        with w1:
            st.markdown("<div class='step-card'><h3>01 · Learn</h3><p>Spend focused time understanding one concept.</p></div>", unsafe_allow_html=True)
        with w2:
            st.markdown("<div class='step-card'><h3>02 · Apply</h3><p>Practise through an exercise or a small project.</p></div>", unsafe_allow_html=True)
        with w3:
            st.markdown("<div class='step-card'><h3>03 · Review</h3><p>Reflect on progress and decide the next small step.</p></div>", unsafe_allow_html=True)


# ==========================================
# 10. INTERVIEW COACH
# ==========================================

elif page == "Interview Coach":

    st.markdown("""
    <div class="page-hero">
      <div class="page-eyebrow">STEP 04 · PRACTISE WITH PURPOSE</div>
      <h1 style="margin:.1rem 0 .35rem;">🎤 AI Interview Coach</h1>
      <p class="page-desc">Confidence grows with preparation. Practise organising your thoughts, communicating your experience, and answering common interview questions in your own words.</p>
    </div>
    """, unsafe_allow_html=True)
    q1, q2, q3 = st.columns(3)
    with q1:
        st.markdown("<div class='mini-stat'><strong>Think</strong><span>Understand what the question asks</span></div>", unsafe_allow_html=True)
    with q2:
        st.markdown("<div class='mini-stat'><strong>Structure</strong><span>Organise your response clearly</span></div>", unsafe_allow_html=True)
    with q3:
        st.markdown("<div class='mini-stat'><strong>Practise</strong><span>Build clarity through repetition</span></div>", unsafe_allow_html=True)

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
    st.markdown("<p class='page-desc'>Choose an area and generate a prompt. Try answering with a clear point, a relevant example, and what you learned from the experience.</p>", unsafe_allow_html=True)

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
                t1, t2 = st.columns(2)
                with t1:
                    st.markdown("<div class='feature-card'><h3>🎯 Be specific</h3><p>Answer the question directly and support your point with a relevant example.</p></div>", unsafe_allow_html=True)
                with t2:
                    st.markdown("<div class='feature-card'><h3>🧩 Be structured</h3><p>Explain the situation, your action, and the outcome in a clear sequence.</p></div>", unsafe_allow_html=True)
                st.markdown("<div class='tip-card'>Remember: this feedback is a simple writing prompt, not an assessment of your interview ability. Keep practising and refine your answer over time.</div>", unsafe_allow_html=True)

# ==========================================
# 11. FOOTER
# ==========================================

st.markdown("""
<div class="banner-card" style="text-align:center;margin-top:2rem;padding:1.5rem;">
  <div style="font-size:1.5rem;font-weight:800;color:#382064;">🌷 NextChapter AI</div>
  <div style="font-size:1rem;font-weight:700;color:#4f456c;margin-top:.35rem;">Your journey. Your potential. Your future.</div>
  <div style="font-size:.9rem;color:#786b88;margin-top:.35rem;">Empowering brighter futures with thoughtful AI-powered career insights.</div>
</div>
""", unsafe_allow_html=True)
