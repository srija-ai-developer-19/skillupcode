 import streamlit as st
import ast

st.set_page_config(page_title="AI Interview Prep", page_icon="🤖", layout="wide")

st.title("🤖 AI Interview Prep Assistant")
st.write("GenAI Powered - Resume Analyzer + Code Reviewer + Mock Interview")

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    pwd = st.text_input("Password", type="password")
    lang = st.selectbox("Language", ["English Only", "Telugu + English"])
    if st.button("Login"):
        if name and email and pwd:
            st.session_state.logged_in = True
            st.session_state.name = name
            st.session_state.lang = lang
            st.rerun()
        else:
            st.error("Fill all fields")
else:
    st.success(f"Welcome {st.session_state.name} - AI Mode ON")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    tab1, tab2, tab3 = st.tabs(["Resume AI", "Code AI", "Mock Interview AI"])

    with tab1:
        st.subheader("Paste Your Resume")
        resume = st.text_area("Resume Text", height=180)
        if st.button("Analyze Resume with AI"):
            if "python" in resume.lower():
                st.success("Python skill found - Good")
            else:
                st.warning("Add Python skill - Recruiters search Python first")
            if "ai" in resume.lower() or "streamlit" in resume.lower():
                st.success("AI / Streamlit found - This will impress recruiters")
            else:
                st.error("Add this project: AI Interview Prep Assistant")
            st.info("AI Suggestion: Add Projects section first. Skills tarvatha Projects pettu.")

    with tab2:
        st.subheader("Paste Python Code")
        code = st.text_area("Code", height=180)
        if st.button("AI Code Review"):
            try:
                ast.parse(code)
                st.success("Code Valid - Score 8/10")
                st.write("AI Feedback: Add function name, add comments")
            except Exception as e:
                st.error(f"AI Found Error: {e}")

    with tab3:
        st.subheader("Mock Interview")
        role = st.selectbox("Role", ["Python Developer", "SQL Developer", "Frontend Developer"])
        if st.button("Start Mock Interview"):
            st.info(f"Question for {role}: Explain your AI project in 2 minutes.")
            st.write("Best Answer Structure: Problem -> AI Solution -> Tech Used -> Result")
