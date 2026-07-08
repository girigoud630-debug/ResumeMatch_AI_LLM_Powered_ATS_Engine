import streamlit as st
from main import extract_text_from_pdf, analyze_resume

st.title("📄 AI Resume Matcher")

resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
jd = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume and jd:
        text = extract_text_from_pdf(resume)

        with st.spinner("Analyzing..."):
            result = analyze_resume(text, jd)

    if "error" in result:
        st.error(result["error"])
    else:
        if not isinstance(result, dict):
            st.error("Invalid AI response")
            st.stop()

    score = int(result.get("match_score", 0))
    score = max(0, min(score, 100))

    st.subheader("📊 Match Score")
    st.progress(score / 100)
    st.write(f"**{score}% Match**")

    st.success("✅ Matching Skills")
    st.markdown(
        " ".join([f"`{skill}`" for skill in result.get("matching_skills", [])])
    )

    st.error("❌ Missing Skills")
    st.markdown(
        " ".join([f"`{skill}`" for skill in result.get("missing_skills", [])])
    )

    st.subheader("💡 Suggestions")
    for s in result.get("suggestions", []):
        st.write(f"- {s}")