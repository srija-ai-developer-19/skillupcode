import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="VivaAI", page_icon="🎤")
if "user" not in st.session_state:
    st.session_state.user = st.query_params.get("user", "")
if "mail" not in st.session_state:
    st.session_state.mail = st.query_params.get("mail", "")
if "history" not in st.session_state:
    st.session_state.history = []
if "doubts" not in st.session_state:
    st.session_state.doubts = []
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = ""
if "questions" not in st.session_state:
    st.session_state.questions = []
if "ans_key" not in st.session_state:
    st.session_state.ans_key = 0
def speak(text):
    js = f"window.speechSynthesis.speak(new SpeechSynthesisUtterance('{text}'))"
    components.html(f"<script>{js}</script>", height=0)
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
            st.query_params["user"] = name
            st.query_params["mail"] = mail
            st.rerun()
else:
    st.title("🎤 VivaAI Mock Interviewer")
    st.write(f"Welcome, {st.session_state.user}")
    st.write(f"Mail: {st.session_state.mail}")
    if st.button("Logout"):
        st.session_state.user = ""
        st.session_state.mail = ""
        st.session_state.history = []
        st.session_state.doubts = []
        st.session_state.q_index = 0
        st.session_state.feedback = ""
        st.session_state.questions = []
        st.query_params.clear()
        st.rerun()
    method = st.radio("Choose Method", ["Project Name", "Upload PDF"])
    proj = ""
    category = ""
    if method == "Project Name":
        proj = st.text_input("Project Name")
        if proj and proj.lower() == "purpy":
            category = st.selectbox("What is the category of Purpy?", ["Ecommerce", "Chat App", "Food Delivery", "Other"])
        if st.button("Start Interview"):
            if not proj:
                st.error("Enter project name")
            else:
                if proj.lower() == "purpy" and category == "Ecommerce":
                    st.session_state.questions = [f"What did you build in {proj}?", "How does cart and wishlist work in your ecommerce?", "What was the hardest part in Purpy?", "How will you improve Purpy?"]
                elif proj.lower() == "purpy":
                    st.session_state.questions = [f"What did you build in {proj}?", "What was the hardest part?", "How will you improve it?"]
                else:
                    st.session_state.questions = [f"What did you build in {proj}?", "What was the hardest part?", "How will you improve it?"]
                st.session_state.q_index = 0
                st.session_state.feedback = ""
                st.success("Interview Started!")
    else:
        pdf = st.file_uploader("Upload PDF", type=["pdf"])
        if pdf is not None:
            st.success("PDF Uploaded!")
            st.session_state.questions = ["What is your project about?", "What technologies did you use?", "What was the hardest part?", "How will you improve it?"]
            if st.button("Start Interview from PDF"):
                st.session_state.q_index = 0
                st.session_state.feedback = ""
                st.success("Interview Started from PDF!")
    if st.session_state.questions and st.session_state.q_index < len(st.session_state.questions):
        q = st.session_state.questions[st.session_state.q_index]
        st.info(q)
        if st.button("🎙️ Speak Question"):
            speak(q)
            st.write("Speaking: " + q)
        ans = st.text_input("Your Answer", key=f"ans_{st.session_state.ans_key}")
        if st.button("Submit Answer"):
            if not ans:
                st.error("Type your answer")
            else:
                low = ans.lower()
                if "technologies" in q.lower():
                    if "python" in low or "streamlit" in low or "html" in low:
                        score = 8
                    else:
                        score = 2
                elif "cart" in q.lower():
                    if "cart" in low and "add" in low:
                        score = 8
                    else:
                        score = 3
                elif "wishlist" in q.lower():
                    if "wishlist" in low or "save" in low:
                        score = 8
                    else:
                        score = 3
                else:
                    score = min(10, len(ans.split()) * 2)
                if score >= 8:
                    fb = f"Correct! Score: {score}/10. Good answer."
                elif score >= 4:
                    fb = f"Partially Correct. Score: {score}/10. Add more points."
                else:
                    fb = f"Wrong. Score: {score}/10. This answer is not related to this question."
                st.session_state.feedback = fb
                st.session_state.history.append((q, ans, fb))
                st.session_state.q_index += 1
                st.session_state.ans_key += 1
                st.rerun()
    if st.session_state.feedback:
        st.success(st.session_state.feedback)
    st.subheader("History - Previous Questions")
    for i, item in enumerate(st.session_state.history):
        st.write(f"{i+1}. Q: {item[0]}")
        st.write(f"Your Answer: {item[1]}")
        st.write(f"Feedback: {item[2]}")
        st.write("---")
    st.subheader("Ask Doubt")
    user_msg = st.chat_input("Ask doubt here...")
    if user_msg:
        msg = user_msg.lower()
        last_q = st.session_state.history[-1][0] if st.session_state.history else "No question yet"
        last_a = st.session_state.history[-1][1] if st.session_state.history else "No answer yet"
        if "get answer" in msg or "proper answer" in msg or "can i get" in msg or msg.strip() == "answer":
            reply = f"Proper Answer for '{last_q}' : I built this project using Python and Streamlit. It has login, cart, wishlist and chat features. My answer was: {last_a}. In interview, say what you built, how it works, and give one example."
        elif "correct" in msg or "score" in msg:
            reply = f"For '{last_q}' : {st.session_state.feedback}. Proper Answer: Explain what you built, how it works, and one example."
        elif "login" in msg:
            reply = "Login means user enters name, mail and password. We save it in session and URL, so refresh will not logout."
        elif "cart" in msg:
            reply = "Cart means user adds items to a list and can buy later. We store items in a list and show total price."
        elif "wishlist" in msg:
            reply = "Wishlist means user saves items for later. It is different from cart. Cart is for buying now, wishlist is for saving."
        elif "purpy" in msg:
            reply = "Purpy is an ecommerce project. It has login, cart, wishlist and chat pages."
        elif "python" in msg:
            reply = "Python is used for logic, login check, and interview question logic in this project."
        elif "technologies" in msg:
            reply = "Technologies used in this project are Python and Streamlit. Python for logic, Streamlit for UI."
        else:
            reply = f"Answer for your doubt '{user_msg}' : For question '{last_q}', your answer '{last_a}' is saved in History. Proper answer is to explain with example in English."
        st.session_state.doubts.append((user_msg, reply))
        st.rerun()
    st.subheader("My Doubts")
    for i, d in enumerate(st.session_state.doubts):
        st.write(f"Doubt: {d[0]}")
        st.write(f"Answer: {d[1]}")
        if st.button(f"Remove Doubt {i+1}"):
            st.session_state.doubts.pop(i)
            st.rerun()
        st.write("---")
