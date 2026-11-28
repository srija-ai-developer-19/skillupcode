import streamlit as st
st.set_page_config(page_title="VivaAI", page_icon="🎤")
if "user" not in st.session_state:
    st.session_state.user = ""
if "mail" not in st.session_state:
    st.session_state.mail = ""
if "chat" not in st.session_state:
    st.session_state.chat = []
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = ""
if not st.session_state.user:
    st.title("🎤 VivaAI Login")
    name = st.text_input("Enter Your Name")
    mail = st.text_input("Enter Your Mail")
    pwd = st.text_input("Password", type="password")
    if st.button("Login"):
        if not name or not mail or not pwd:
            st.error("Enter name, mail and password")
        elif "@" not in mail:
            st.error("Enter valid mail")
        else:
            st.session_state.user = name
            st.session_state.mail = mail
            st.rerun()
else:
    st.title("🎤 VivaAI Mock Interviewer")
    st.write(f"Welcome, {st.session_state.user}")
    st.write(f"Mail: {st.session_state.mail}")
    if st.button("Logout"):
        st.session_state.user = ""
        st.session_state.mail = ""
        st.session_state.chat = []
        st.session_state.q_index = 0
        st.session_state.feedback = ""
        st.rerun()
    proj = st.text_input("Project Name")
    questions = [f"What did you build in {proj}?", "What was the hardest part?", "How will you improve it?"]
    if st.button("Start Interview"):
        if not proj:
            st.error("Enter project name")
        else:
            st.session_state.q_index = 0
            st.session_state.feedback = ""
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
                score = min(10, len(ans.split()) * 2)
                if score >= 8:
                    st.session_state.feedback = f"Correct! Score: {score}/10. Good answer."
                elif score >= 4:
                    st.session_state.feedback = f"Partially Correct. Score: {score}/10. Add more points."
                else:
                    st.session_state.feedback = f"Wrong / Too Short. Score: {score}/10. Explain more."
                st.session_state.chat.append((questions[st.session_state.q_index], ans, st.session_state.feedback))
                st.session_state.q_index += 1
                st.rerun()
    if st.session_state.feedback:
        st.success(st.session_state.feedback)
    st.subheader("Chat Section")
    for item in st.session_state.chat:
        if len(item) == 3:
            st.write(f"AI: {item[0]}")
            st.write(f"You: {item[1]}")
            st.write(f"Feedback: {item[2]}")
        else:
            st.write(f"You: {item[0]}")
            st.write(f"AI: {item[1]}")
    user_msg = st.chat_input("Ask doubt here...")
    if user_msg:
        msg = user_msg.lower()
        last = st.session_state.feedback if st.session_state.feedback else "No answer submitted yet"
        if "correct" in msg or "score" in msg or "above question" in msg:
            reply = f"Yes, for your last answer: {last}"
        elif "login" in msg:
            reply = "Login page means user enters mail and password, we check in session_state."
        elif "cart" in msg:
            reply = "Cart means user adds items, we store in list and show total."
        elif "wishlist" in msg:
            reply = "Wishlist means user saves items for later, separate from cart."
        elif "python" in msg:
            reply = "Python is used for logic and AI in this project."
        elif "project" in msg:
            reply = "Explain your project in 3 points: what you built, how you built, why you built."
        elif "interview" in msg:
            reply = "Interview lo first project gurinchi, tarvatha hardest part gurinchi adugutharu."
        else:
            reply = f"Your doubt: {user_msg}. Daniki answer: {last}"
        st.session_state.chat.append((user_msg, reply))
        st.rerun()
