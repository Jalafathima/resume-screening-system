# 🚀 AI Resume Screening System (ATS)

## 📌 Overview
This project is an **AI-powered Applicant Tracking System (ATS)** that automatically analyzes resumes, matches them with job descriptions, and ranks candidates based on relevance.

It helps recruiters save time and improve hiring efficiency using **Machine Learning and NLP**.

---

## 🎯 Features

- 📄 Resume parsing (PDF support)
- 🧠 NLP-based job matching
- 📊 Candidate ranking system
- 📈 Interactive dashboard
- 🟢 Skill extraction
- 🔴 Skill gap analysis
- 🤖 AI-based improvement suggestions
- 📄 Resume preview inside app
- 📥 Downloadable report (CSV)

---

## 🧠 How It Works

1. Upload resumes (PDF)
2. Enter job description
3. System preprocesses text using NLP
4. Computes similarity using TF-IDF + Cosine Similarity
5. Ranks candidates based on match score
6. Displays:
   - Match %
   - Skills found
   - Missing skills
   - AI suggestions

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Scikit-learn
- spaCy
- Plotly
- PDFMiner

---

## 📂 Project Structure


resume-screening-system/
│── app.py
│── requirements.txt
│── README.md
│
├── utils/
│ ├── parser.py
│ ├── preprocess.py
│ ├── similarity.py
│
├── data/
│ ├── resumes/
│ └── job_desc/


---

## ▶️ Run Locally

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Jalafathima/resume-screening-system.git
cd resume-screening-system

2️⃣ Create virtual environment

python -m venv venv
venv\Scripts\activate

3️⃣ Install dependencies

pip install -r requirements.txt
python -m spacy download en_core_web_sm

4️⃣ Run the app

streamlit run app.py

📊 Sample Output

Candidate: John Doe  
Match Score: 87%  
Skills: Python, ML, SQL  
Missing: AWS, Docker  