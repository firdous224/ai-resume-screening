# src/skill_extractor.py
import os

def load_skills(file_path="data/skills_list.txt"):
    """Load list of target skills from a text file."""
    with open(file_path, "r", encoding="utf-8") as f:
        skills = [line.strip().lower() for line in f if line.strip()]
    return skills

def extract_skills_from_resume(resume_text, skills):
    """Return skills found in a resume."""
    found = [skill for skill in skills if skill in resume_text.lower()]
    return list(set(found))  # remove duplicates

def match_score(resume_skills, job_skills):
    """Calculate match percentage."""
    if not job_skills:
        return 0
    overlap = len(set(resume_skills) & set(job_skills))
    return round((overlap / len(job_skills)) * 100, 2)
