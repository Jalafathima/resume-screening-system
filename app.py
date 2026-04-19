import streamlit as st
import pandas as pd
import plotly.express as px
import tempfile
import base64

from utils.preprocess import preprocess
from utils.similarity import compute_similarity, extract_skills
from utils.parser import extract_resume_text

# 🔥 Page config
st.set_page_config(page_title="AI ATS Dashboard", layout="wide")

st.title("🚀 AI Resume Screening & ATS Dashboard")

# 🔹 Sidebar
st.sidebar.header("⚙️ Job Settings")

skills_list = st.sidebar.multiselect(
    "Required Skills",
    ["Python","Machine Learning","SQL","Data Analysis","NLP","AWS","Docker"],
    default=["Python","Machine Learning","SQL"]
)

# 🔹 Inputs
job_desc = st.text_area("📄 Job Description")
uploaded_files = st.file_uploader("📤 Upload Resumes (PDF only)", accept_multiple_files=True)

# 🔥 Button
if st.button("🚀 Run ATS Analysis"):
    
    if not job_desc or not uploaded_files:
        st.warning("⚠️ Please enter job description and upload resumes")
    
    else:
        resumes = []
        raw_texts = []
        names = []
        files_data = []   # store raw PDF bytes
        
        for file in uploaded_files:
            
            file_bytes = file.getvalue()  # 🔥 FIX: store raw bytes
            files_data.append(file_bytes)
            
            # Save temp file for parsing
            with tempfile.NamedTemporaryFile(delete=False) as tmp:
                tmp.write(file_bytes)
                temp_path = tmp.name
            
            text = extract_resume_text(temp_path)
            
            raw_texts.append(text)
            resumes.append(preprocess(text))
            names.append(file.name)
        
        # 🔹 Similarity
        job_processed = preprocess(job_desc)
        scores = compute_similarity(resumes, job_processed)
        
        # 🔹 DataFrame
        df = pd.DataFrame({
            "Candidate": names,
            "Score": scores
        })
        
        df["Score %"] = (df["Score"] * 100).round(2)
        df = df.sort_values(by="Score", ascending=False).reset_index(drop=True)
        
        # 🔥 Metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("👥 Total Candidates", len(df))
        col2.metric("🏆 Best Match", f"{df.iloc[0]['Score %']}%")
        col3.metric("📈 Avg Score", f"{df['Score %'].mean():.2f}%")
        
        # 🔥 Download Report
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download Report", csv, "ATS_Report.csv", "text/csv")
        
        # 🔥 Chart
        st.subheader("📊 Score Distribution")
        fig = px.bar(df, x="Candidate", y="Score %", color="Score %")
        st.plotly_chart(fig, use_container_width=True)
        
        # 🔥 Table
        st.subheader("📋 Candidate Ranking")
        st.dataframe(df, use_container_width=True)
        
        # 🔥 AI Suggestion Function
        def generate_suggestions(found, missing, score):
            suggestions = []
            
            if score < 50:
                suggestions.append("❗ Low match: Improve core skills.")
            elif score > 80:
                suggestions.append("🌟 Strong candidate!")
            
            if missing:
                suggestions.append(f"📚 Learn: {', '.join(missing)}")
            
            if "Python" not in found:
                suggestions.append("🐍 Add Python projects.")
            
            if "Machine Learning" not in found:
                suggestions.append("🤖 Add ML experience.")
            
            if not suggestions:
                suggestions.append("✅ Resume looks good!")
            
            return suggestions
        
        # 🔥 Candidate Details
        st.subheader("🔎 Candidate Analysis")
        
        for i, row in df.iterrows():
            st.markdown("---")
            
            st.subheader(f"👤 {row['Candidate']}")
            st.progress(int(row["Score %"]))
            st.write(f"✅ Match Score: {row['Score %']}%")
            
            found = extract_skills(raw_texts[i], skills_list)
            missing = list(set(skills_list) - set(found))
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.success(f"🟢 Skills Found: {found}")
            
            with col2:
                st.error(f"🔴 Missing Skills: {missing}")
            
            # 🤖 AI Suggestions
            st.markdown("### 🤖 AI Suggestions")
            for s in generate_suggestions(found, missing, row["Score %"]):
                st.write(s)
            
            # 📄 PDF Preview (FIXED)
            st.markdown("### 📄 Resume Preview")
            pdf_base64 = base64.b64encode(files_data[i]).decode('utf-8')
            st.markdown(f"""
            <iframe src="data:application/pdf;base64,{pdf_base64}" 
            width="100%" height="500px"></iframe>
            """, unsafe_allow_html=True)
            
            # 📥 Download Resume
            st.download_button(
                f"📥 Download {row['Candidate']}",
                data=files_data[i],
                file_name=row['Candidate']
            )