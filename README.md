# ✨ NextChapter AI
### Your future deserves a better beginning.

**NextChapter AI** is a career-support web application designed to help individuals understand their existing skills, explore job requirements, identify skill gaps and prepare for interviews.

The project brings four practical career-preparation tools into one interface, helping users move from understanding their current capabilities to identifying meaningful next steps.

<p align="center">
  <a href="https://nextchapterai-career.streamlit.app/"><strong>🚀 Live Application</strong></a>
  &nbsp; · &nbsp;
  <a href="https://github.com/shruyuna43-bit/NextChapter-AI"><strong>💻 Source Code</strong></a>
</p>

---

## 📌 Project Overview

Career planning can be challenging when people are unsure how their current skills align with the roles they want to pursue.

NextChapter AI addresses this challenge through a simple workflow:

1. Upload a resume and explore the skills it contains.
2. Compare those skills against a job description.
3. Identify potential areas for improvement.
4. Explore a learning roadmap for the identified skill gaps.
5. Practise answering common interview questions.

The goal is to make career exploration more structured, approachable and actionable.

## 🚀 Core Features

### 1. 📄 Resume Analyzer
- Upload a resume in PDF format.
- Extract readable text from the document.
- Identify skills across predefined categories.
- Display detected skills for review.

### 2. 🎯 Job Match Intelligence
- Paste a job description into the application.
- Identify skills mentioned in the role requirements.
- Compare required skills with detected resume skills.
- Display matching skills and potential skill gaps.
- Calculate an indicative skill-overlap score.

### 3. 🌱 Personalised Learning Roadmap
- View skills identified as development opportunities.
- Explore a learning goal for each missing skill.
- Follow suggested steps involving learning, practice and mini-projects.
- Use a simple weekly learning rhythm to organise progress.

### 4. 🎤 Interview Coach
- Select an interview category:
  - General Interview
  - Technical Interview
  - Communication Skills
  - Career Goals
- Generate a practice question from the selected category.
- Write and review your response.
- Receive basic feedback based on answer length and practical writing suggestions.

---

## 🔄 How It Works

```text
        START
          |
          v
    Upload PDF Resume
          |
          v
    Extract Resume Text
          |
          v
    Detect Existing Skills
          |
          v
    Paste Job Description
          |
          v
    Compare Skill Sets
          |
          v
    Identify Skill Gaps
          |
          v
    Explore Learning Roadmap
          |
          v
    Practise Interview Questions
          |
          v
     NEXT CAREER STEP
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and processing |
| Streamlit | Interactive web application |
| PyPDF | PDF text extraction |
| Pandas | Data-processing dependency |
| Plotly | Visualisation dependency |
| Requests | HTTP request handling |
| Regular Expressions | Pattern-based skill detection |

## 🏗️ Project Structure

```text
NextChapter-AI/
│
├── app.py
│   └── Main Streamlit application
│
├── requirements.txt
│   └── Project dependencies
│
├── README.md
│   └── Project documentation
│
├── LICENSE
│   └── Repository license
│
└── .gitignore
    └── Git exclusion rules
```

## 💻 Run Locally

### Prerequisites

- Python 3.9 or later
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/shruyuna43-bit/NextChapter-AI.git
```

### 2. Navigate to the project directory

```bash
cd NextChapter-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the application

```bash
streamlit run app.py
```

The application will open in your browser at the local Streamlit address displayed in your terminal.

---

## ⚙️ Current Implementation & Scope

NextChapter AI is an evolving project. The current implementation uses predefined skill categories and rule-based text matching to identify skills from resumes and job descriptions.

**Current implementation details:**
- Resume text extraction uses PyPDF.
- Skill identification uses predefined keywords and regular-expression matching.
- Job matching is based on the overlap between detected skill sets.
- The displayed match score represents skill overlap, not an assessment of overall candidate suitability.
- The Interview Coach uses predefined question categories and basic response-length feedback.

A fine-tuned DistilBERT model is not currently integrated into the running application. The current version should therefore be understood as a rule-based career-support prototype, not a fully model-powered AI assessment system.

## 🔮 Future Scope

Potential areas for further development include:

- Integrating a trained NLP model for more context-aware skill extraction.
- Improving job-description analysis and semantic skill matching.
- Providing more detailed, role-specific learning recommendations.
- Introducing AI-assisted interview feedback and answer evaluation.
- Adding progress tracking and user-specific career goals.
- Expanding support for additional resume formats.

## 🎯 Project Objective

NextChapter AI aims to make career preparation more accessible by connecting resume insights, job requirements, skill development and interview practice in one place.

It is built around a simple idea:

**Understand where you are. Discover where you can grow. Take the next step with confidence.**

---

## 🔗 Explore the Project

| Resource | Link |
|---|---|
| Live Application | [Launch NextChapter AI](https://nextchapterai-career.streamlit.app/) |
| GitHub Repository | [View Source Code](https://github.com/shruyuna43-bit/NextChapter-AI) |
| Main Application | [app.py](https://github.com/shruyuna43-bit/NextChapter-AI/blob/main/app.py) |

---

<p align="center">
  <strong>NextChapter AI</strong><br/>
  Your journey. Your potential. Your future. 🌷
</p>
