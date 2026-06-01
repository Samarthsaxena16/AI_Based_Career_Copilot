import streamlit as st
from utilities.resume_chat import (
    chunk_text,
    create_vector_store,
    chat_with_resume
)
from utilities.analyzer import analyze_resume
from utilities.pdf_reader import extract_text
from utilities.jd_matcher import match_resume
from utilities.skill_gap import skill_gap_analysis
from utilities.interview_generator import generate_questions
from utilities.resume_rewriter import rewrite_resume_point
from utilities.resume_comparator import compare_resumes

st.set_page_config(
    page_title="AI Career Copilot",
    page_icon="",
    layout="wide"
)

# ==========================
# TITLE
# ==========================

st.title(" AI Career Copilot")

# ==========================
# SIDEBAR
# ==========================

st.sidebar.title(" Navigation")

option = st.sidebar.radio(
    "Choose Feature",
    [
        "ATS Analysis",
        "JD Matching",
        "Skill Gap Analysis",
        "Interview Questions",
        "Resume Rewriter",
        "Resume Chat",
        "Resume Comparison"
    ]
)

# ==========================
# RESUME UPLOAD
# ==========================

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

resume_text = None

if uploaded_file:
    resume_text = extract_text(uploaded_file)
    st.success(" Resume Uploaded Successfully")

# ==========================
# ATS ANALYSIS
# ==========================

if option == "ATS Analysis":

    st.header(" ATS Analysis")

    if resume_text:

        if st.button("Analyze Resume"):

            with st.spinner("Analyzing Resume..."):

                result = analyze_resume(
                    resume_text
                )

            st.write(result)

    else:
        st.warning(" Please upload a resume first.")

# ==========================
# JD MATCHING
# ==========================

elif option == "JD Matching":

    st.header(" Job Description Matching")

    if resume_text:

        job_description = st.text_area(
            "Paste Job Description"
        )

        if st.button("Match Resume"):

            with st.spinner("Matching Resume..."):

                result = match_resume(
                    resume_text,
                    job_description
                )

            st.markdown(result)

    else:
        st.warning(" Please upload a resume first.")

# ==========================
# SKILL GAP ANALYSIS
# ==========================

elif option == "Skill Gap Analysis":

    st.header(" Skill Gap Analysis")

    if resume_text:

        target_role = st.text_input(
            "Target Role"
        )

        if st.button("Analyze Skill Gap"):

            with st.spinner("Analyzing Skills..."):

                result = skill_gap_analysis(
                    resume_text,
                    target_role
                )

            st.write(result)

    else:
        st.warning(" Please upload a resume first.")

# ==========================
# INTERVIEW QUESTIONS
# ==========================

elif option == "Interview Questions":

    st.header(" Interview Question Generator")

    if resume_text:

        if st.button("Generate Questions"):

            with st.spinner("Generating Questions..."):

                result = generate_questions(
                    resume_text
                )

            st.write(result)

    else:
        st.warning(" Please upload a resume first.")

# ==========================
# RESUME REWRITER
# ==========================

elif option == "Resume Rewriter":

    st.header(" Resume Bullet Rewriter")

    bullet_point = st.text_area(
        "Enter Resume Bullet Point"
    )

    if st.button("Rewrite Bullet Point"):

        with st.spinner("Rewriting..."):

            result = rewrite_resume_point(
                bullet_point
            )

        st.write(result)

# ==========================
# RESUME COMPARISON
# ==========================

elif option == "Resume Comparison":

    st.header(" Multi Resume Comparison")

    uploaded_resumes = st.file_uploader(
        "Upload Multiple Resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_resumes:

        all_resumes = ""

        for resume in uploaded_resumes:

            text = extract_text(resume)

            all_resumes += f"""

Resume Name:
{resume.name}

Resume Content:
{text}

"""

        if st.button("Compare Resumes"):

            with st.spinner("Comparing Resumes..."):

                result = compare_resumes(
                    all_resumes
                )

            st.write(result)
elif option == "Resume Chat":

    st.header("💬 Chat With Resume")

    if resume_text:

        question = st.text_input(
            "Ask anything about your resume"
        )

        if question:

            chunks = chunk_text(
                resume_text
            )

            index = create_vector_store(
                chunks
            )

            answer = chat_with_resume(
                question,
                chunks,
                index
            )

            st.write(answer)

    else:
        st.warning(
            "Please upload a resume first."
        )