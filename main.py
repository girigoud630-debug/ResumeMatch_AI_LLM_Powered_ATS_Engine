import os
from openai import OpenAI
from dotenv import load_dotenv
import PyPDF2
import json

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def analyze_resume(resume_text, job_desc):
    prompt = f"""
    Compare the resume and job description.

    Resume:
    {resume_text}

    Job Description:
    {job_desc}

    Return ONLY valid JSON format and do not include any explanations. The JSON should have the following structure:
    {{
        "match_score": number (0-100),
        "matching_skills": [list],
        "missing_skills": [list],
        "suggestions": [list]
    }}"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        return {"error": content}