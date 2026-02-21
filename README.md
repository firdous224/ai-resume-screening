# 🧠 AI Resume Screening System

An intelligent Resume Screening and Talent Analytics Dashboard built using Python and Streamlit.

This system automatically analyzes resumes against a Job Description and ranks candidates based on skill matching, score calculation, and skill gap analysis.

---

## 🚀 Features

- 📄 Upload multiple resumes (PDF & DOCX)
- 🔎 OCR support for scanned/image-based resumes (Tesseract OCR)
- 🧠 Automatic skill extraction
- 🎯 Job Description matching
- 📊 Candidate ranking with match percentage
- 📉 Skill gap detection
- 📈 Analytics dashboard with visual insights
- 📥 Export results as CSV

---

## 🛠 Technologies Used

- Python
- Streamlit
- PyMuPDF (PDF text extraction)
- Pytesseract (OCR)
- Pandas
- Scikit-learn
- NLP preprocessing techniques

---

## 📂 Project Structure

AI-Resume-Screening/
│
├── src/
│   ├── app_streamlit.py
│   ├── preprocessing.py
│   ├── skill_extractor.py
│   ├── utils_text_extract.py
│
├── data/
│   ├── resumes/
│   ├── cleaned_text/
│   ├── extracted_text/
│   └── skills_list.txt
│
├── requirements.txt
├── .gitignore
└── README.md

---

## ⚙ Installation Guide

### 1️⃣ Clone the Repository

git clone https://github.com/YOUR_USERNAME/ai-resume-screening.git
cd ai-resume-screening

---

### 2️⃣ Create Virtual Environment

python -m venv venv
venv\Scripts\activate

---

### 3️⃣ Install Dependencies

pip install -r requirements.txt

---

## 🧩 OCR Requirement (Important)

To process scanned resumes, you must install **Tesseract OCR** manually.

Download from:
https://github.com/UB-Mannheim/tesseract/wiki

Install to:

C:\Program Files\Tesseract-OCR

Make sure the path is configured in:

src/utils_text_extract.py

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

---

## ▶ Run the Application

streamlit run src/app_streamlit.py

The application will open automatically in your browser.

---

## 📊 How It Works

1. Upload resumes.
2. Paste the Job Description.
3. Click Analyze.
4. View ranked candidates.
5. Review skill gaps.
6. Download analytics report.

---

## 🎯 Use Cases

- HR recruitment automation
- Campus placement screening
- Talent analytics systems
- Skill gap evaluation tools
- Resume shortlisting dashboards

---

## 🔮 Future Enhancements

- AI-based reasoning for candidate scores
- Resume preview panel
- Role-based skill models
- Cloud deployment without local OCR
- Advanced visual dashboards

---

---

## 📸 Screenshots

### 📊 Dashboard
![Dashboard](assets/Dashboard.png)

### 🏆 Candidate Ranking
![Ranking](assets/Ranking.png)

### 📉 Skill Gap Analysis
![Skill Gap](assets/skill_gap.png)

## 👨‍💻 Author

Firdous Banglewale

---

⭐ If you found this project useful, feel free to star the repository.