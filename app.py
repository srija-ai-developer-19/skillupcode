import streamlit as st
st.set_page_config(page_title="VivaAI", page_icon="🎤")
st.title("🎤 VivaAI Mock Interviewer")
st.write("Enter your project name, AI will ask questions")
proj = st.text_input("Project Name")
if st.button("Start Interview"):
    if not proj:
        st.error("Please enter project name")
    else:
        st.success("Interview Started!")
        st.write(f"Q1: What did you build in {proj}?")
        st.write("Q2: What was the hardest part in this project?")
        st.write("Q3: How will you improve this project further?")
        st.text_area("Resume Line", value="Built VivaAI using Python LLM RAG TensorFlow PyTorch")
