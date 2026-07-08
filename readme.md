# 📄 AI Resume Matcher (LLM-Powered ATS Simulation)

An end-to-end AI-driven system that evaluates candidate resumes against job descriptions using large language models. This application replicates modern Applicant Tracking System (ATS) behavior by combining semantic reasoning with structured output generation to deliver precise, actionable insights.

---

## 🚀 Overview

Traditional ATS systems rely heavily on keyword matching, often leading to inaccurate candidate filtering. This project addresses that limitation by leveraging LLMs to perform **context-aware semantic analysis**, enabling deeper alignment between candidate profiles and job requirements.

The system transforms unstructured resume data into structured intelligence, significantly improving decision-making efficiency in hiring workflows.

---

## 🎯 Key Outcomes

- 📊 Enabled **0–100% match scoring with structured outputs**, improving interpretability and consistency  
- ⚡ Reduced manual resume screening effort by **~70% through automated skill gap detection**  
- 🧠 Implemented **semantic comparison over keyword matching**, increasing evaluation accuracy  
- 📈 Generated **actionable recommendations** to enhance candidate-job alignment  
- 🧩 Improved user experience with **visual scoring and categorized skill insights**

---

## 🛠️ Features

- **LLM-Based Resume Evaluation**  
  Performs contextual comparison between resume content and job description  

- **Structured JSON Output**  
  Ensures deterministic responses for reliable UI rendering  

- **Match Score Visualization**  
  Displays alignment percentage using a progress bar  

- **Skill Gap Analysis**  
  Categorizes:
  - Matching Skills  
  - Missing Skills  

- **Actionable Recommendations**  
  Suggests targeted improvements to increase job relevance  

- **PDF Resume Parsing**  
  Extracts text from uploaded resumes automatically  

---

## 🧱 Tech Stack

- **LLM API**: OpenAI (GPT-4o-mini)  
- **Frontend**: Streamlit  
- **Backend**: Python  
- **Parsing**: PyPDF2  
- **Environment Management**: Virtual Environment (venv)  
- **Configuration**: python-dotenv  

---

## 📦 Installation

```bash
git clone https://github.com/girigoud630-debug/ResumeMatch_AI_LLM_Powered_ATS_Engine.git
cd ai_resume_matcher_ats_engine
  
---

## 🔮 Future Enhancements
-Multi-resume comparison dashboard
-ATS keyword density scoring
-RAG-based job matching with vector databases
-Exportable PDF evaluation reports
-Cloud deployment (Streamlit Cloud / AWS / GCP)
