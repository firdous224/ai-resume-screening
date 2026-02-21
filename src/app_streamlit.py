# src/app_streamlit.py

import streamlit as st
import os
import pandas as pd
from utils_text_extract import extract_text
from preprocessing import clean_text
from skill_extractor import load_skills, extract_skills_from_resume, match_score

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="🧠",
    layout="wide"
)

# --------------------------------------------------
# DARK NEON THEME
# --------------------------------------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: radial-gradient(circle at top, #0F172A 0%, #020617 70%);
    color: #E2E8F0;
    font-family: 'Inter', sans-serif;
}

/* Header */
.neon-title {
    font-size: 44px;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(90deg,#22D3EE,#6366F1,#A855F7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 0 30px rgba(99,102,241,0.7);
}

.subtitle {
    text-align: center;
    color: #94A3B8;
    font-size: 15px;
    margin-top: -8px;
}

/* Glass card */
.card {
    background: rgba(17,24,39,0.75);
    backdrop-filter: blur(12px);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid rgba(99,102,241,0.2);
    box-shadow: 0 0 25px rgba(99,102,241,0.08);
    margin-bottom: 25px;
}

/* Buttons */
.stButton>button {
    width: 100%;
    background: linear-gradient(135deg,#6366F1,#22D3EE);
    border: none;
    padding: 0.9rem;
    border-radius: 14px;
    color: white;
    font-weight: 700;
    letter-spacing: 0.5px;
    transition: 0.3s ease-in-out;
    box-shadow: 0 0 18px rgba(99,102,241,0.5);
}

.stButton>button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 30px rgba(168,85,247,0.9);
}

/* Inputs */
textarea {
    background-color: #0F172A !important;
    color: white !important;
    border-radius: 14px !important;
    border: 1px solid rgba(99,102,241,0.3) !important;
}

.stFileUploader {
    background: #0F172A;
    border-radius: 14px;
    padding: 15px;
    border: 1px solid rgba(99,102,241,0.3);
}

/* Metrics */
.metric-card {
    background: rgba(17,24,39,0.85);
    padding: 25px;
    border-radius: 16px;
    text-align:center;
    border: 1px solid rgba(34,211,238,0.2);
    box-shadow: 0 0 15px rgba(34,211,238,0.15);
}

/* Progress */
.progress-container {
    background: #1E293B;
    border-radius: 50px;
    height: 12px;
    margin-top: 8px;
}

.progress-bar {
    height: 12px;
    border-radius: 50px;
    background: linear-gradient(90deg,#22D3EE,#A855F7);
    box-shadow: 0 0 12px rgba(168,85,247,0.8);
}

footer {visibility:hidden;}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown("""
<div style="padding-top:10px;">
    <div class="neon-title">AI Resume Screening</div>
    <div class="subtitle">
        Intelligent Talent Intelligence Platform <br>
        Powered by Advanced Skill Matching AI
    </div>
</div>
<hr style="border:1px solid rgba(99,102,241,0.2);">
""", unsafe_allow_html=True)

# --------------------------------------------------
# SETUP
# --------------------------------------------------
RESUME_DIR = "data/resumes"
os.makedirs(RESUME_DIR, exist_ok=True)
skills = load_skills()

# --------------------------------------------------
# INPUT SECTION (Single Clean Card)
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("📤 Upload Resumes")
    uploaded_files = st.file_uploader(
        "Upload PDF/DOCX files",
        type=["pdf","docx"],
        accept_multiple_files=True
    )
    if uploaded_files:
        for file in uploaded_files:
            with open(os.path.join(RESUME_DIR,file.name),"wb") as f:
                f.write(file.getbuffer())

with col2:
    st.subheader("📝 Job Description")
    jd_text = st.text_area("Paste Job Description", height=200)

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

analyze = st.button("🚀 Run AI Screening Engine")

# --------------------------------------------------
# ANALYSIS
# --------------------------------------------------
if analyze and jd_text:

    jd_clean = clean_text(jd_text)
    job_skills = [s for s in skills if s in jd_clean]

    results = []
    files = os.listdir(RESUME_DIR)

    for file in files:
        text = extract_text(os.path.join(RESUME_DIR,file))
        resume_clean = clean_text(text)
        resume_skills = extract_skills_from_resume(resume_clean, skills)
        score = match_score(resume_skills, job_skills)
        missing = list(set(job_skills) - set(resume_skills))

        results.append({
            "Filename": file,
            "Score": score,
            "Matched": resume_skills,
            "Missing": missing
        })

    if results:

        df = pd.DataFrame(results).sort_values(by="Score", ascending=False)

        # ---------------- KPI ----------------
        total = len(df)
        best = df.iloc[0]["Score"]
        avg = round(df["Score"].mean(),1)

        m1,m2,m3 = st.columns(3)

        with m1:
            st.markdown(f"<div class='metric-card'><h2 style='color:#22D3EE;'>{total}</h2><p>Total Candidates</p></div>", unsafe_allow_html=True)

        with m2:
            st.markdown(f"<div class='metric-card'><h2 style='color:#6366F1;'>{best}%</h2><p>Top Match</p></div>", unsafe_allow_html=True)

        with m3:
            st.markdown(f"<div class='metric-card'><h2 style='color:#A855F7;'>{avg}%</h2><p>Average Score</p></div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ---------------- Charts ----------------
        st.subheader("📊 Match Score Distribution")
        st.bar_chart(df.set_index("Filename")["Score"])

        st.subheader("📈 Required Skills from Job Description")
        if job_skills:
            skill_series = pd.Series(job_skills).value_counts()
            st.bar_chart(skill_series)

        st.markdown("<hr>", unsafe_allow_html=True)

        # ---------------- Leaderboard ----------------
        st.subheader("🏆 Candidate Leaderboard & Skill Gap")

        for _, row in df.iterrows():

            st.markdown("<div class='card'>", unsafe_allow_html=True)

            st.markdown(f"### {row['Filename']}")
            st.markdown(f"**Match Score:** {row['Score']}%")

            # Progress Bar
            st.markdown(f"""
            <div class="progress-container">
                <div class="progress-bar" style="width:{row['Score']}%;"></div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("**Matched Skills:**")
            st.write(", ".join(row["Matched"]))

            st.markdown("**Missing Skills (Skill Gap): 🎯**")
            if row["Missing"]:
                st.write(", ".join(row["Missing"]))
            else:
                st.success("Perfect Match — No Skill Gaps")

            st.markdown("</div>", unsafe_allow_html=True)

        st.download_button(
            "📥 Export Full Analytics Report",
            df.to_csv(index=False),
            file_name="ai_resume_screening_analytics.csv",
            mime="text/csv"
        )

    else:
        st.warning("Please upload resumes first.")