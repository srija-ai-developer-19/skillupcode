import streamlit as st
st.set_page_config(page_title="VivaAI", page_icon="🎤")
if "user" not in st.session_state:
    st.session_state.user = ""
if "chat" not in st.session_state:
    st.session_state.chat = []
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if not st.session_state.user:
    st.title("🎤 VivaAI Login")
    st.write("Login to start mock interview")
    name = st.text_input("Enter Your Name")
    pwd = st.text_input("Password", type="password")
    if st.button("Login"):
        if not name or not pwd:
            st.error("Enter name and password")
        else:
            st.session_state.user = name
            st.rerun()
else:
    st.title("🎤 VivaAI Mock Interviewer")
    st.write(f"Welcome, {st.session_state.user}")
    if st.button("Logout"):
        st.session_state.user = ""
        st.session_state.chat = []
        st.session_state.q_index = 0
        st.rerun()
    proj = st.text_input("Project Name")
    questions = [f"What did you build in {proj}?", "What was the hardest part?", "How will you improve it?"]
    if st.button("Start Interview"):
        if not proj:
            st.error("Enter project name")
        else:
            st.session_state.q_index = 0
            st.success("Interview Started!")
    if proj and st.session_state.q_index < len(questions):
        st.info(questions[st.session_state.q_index])
        if st.button("🎙️ Speak Question"):
            st.write("Voice: " + questions[st.session_state.q_index])
        ans = st.text_input("Your Answer")
        if st.button("Submit Answer"):
            if not ans:
                st.error("Type your answer")
            else:
                st.session_state.chat.append((questions[st.session_state.q_index], ans))
                st.session_state.q_index += 1
                st.rerun()
    st.subheader("Chat Section")
    for q, a in st.session_state.chat:
        st.write(f"AI: {q}")
        st.write(f"You: {a}")
    user_msg = st.chat_input("Ask doubt here...")
    if user_msg:
        st.session_state.chat.append(("Doubt", user_msg))
        st.write(f"AI: Good question about {user_msg}. Try to explain with example.")
