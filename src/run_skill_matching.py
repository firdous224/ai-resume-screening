# src/run_skill_matching.py
from skill_extractor import load_skills, extract_skills_from_resume, match_score
import os
import pandas as pd

# Paths
cleaned_folder = os.path.join("data", "cleaned_text")
jd_path = os.path.join("data", "jds", "sample_jd.txt")

# Load all skills
skills = load_skills()

# Load job description
with open(jd_path, "r", encoding="utf-8") as f:
    jd_text = f.read().lower()

# Identify job-specific skills
job_skills = [s for s in skills if s in jd_text]
print(f"Job description skills: {job_skills}\n")

# Process each resume
results = []
files = [f for f in os.listdir(cleaned_folder) if f.endswith(".txt")]

for file in files:
    with open(os.path.join(cleaned_folder, file), "r", encoding="utf-8") as f:
        resume_text = f.read()
    resume_skills = extract_skills_from_resume(resume_text, skills)
    score = match_score(resume_skills, job_skills)
    results.append((file, score, ", ".join(resume_skills)))

# Sort by score
results.sort(key=lambda x: x[1], reverse=True)

# Save to CSV
df = pd.DataFrame(results, columns=["Filename", "Match Score (%)", "Skills Found"])
output_csv = "data/results.csv"
df.to_csv(output_csv, index=False)

print(f"✅ Results saved to {output_csv}")
print("\nTop 10 matching resumes:\n")
print(df.head(10).to_string(index=False))
