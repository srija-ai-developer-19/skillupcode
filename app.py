import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="VivaAI", page_icon="🎤")
if "user" not in st.session_state:
    st.session_state.user = st.query_params.get("user", "")
if "mail" not in st.session_state:
    st.session_state.mail = st.query_params.get("mail", "")
if "history" not in st.session_state:
    st.session_state.history = []
if "chat" not in st.session_state:
    st.session_state.chat = []
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = ""
if "questions" not in st.session_state:
    st.session_state.questions = []
if "ans_key" not in st.session_state:
    st.session_state.ans_key = 0
if "last_method" not in st.session_state:
    st.session_state.last_method = ""
if "proj_name" not in st.session_state:
    st.session_state.proj_name = ""
if "proj_cat" not in st.session_state:
    st.session_state.proj_cat = ""
if "built_with" not in st.session_state:
    st.session_state.built_with = "React"
def speak(text):
    safe = text.replace("'", "")
    components.html(f"<script>window.speechSynthesis.speak(new SpeechSynthesisUtterance('{safe}'))</script>", height=0)
def clear_all():
    st.session_state.history = []
    st.session_state.chat = []
    st.session_state.q_index = 0
    st.session_state.feedback = ""
    st.session_state.questions = []
    st.session_state.ans_key += 1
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
        clear_all()
        st.session_state.last_method = ""
        st.query_params.clear()
        st.rerun()
    method = st.radio("Choose Method", ["Project Name", "Upload PDF"])
    if st.session_state.last_method and st.session_state.last_method != method:
        clear_all()
    st.session_state.last_method = method
    proj = ""
    category = ""
    built = "React"
    if method == "Project Name":
        proj = st.text_input("Project Name")
        if proj and proj.lower() == "purpy":
            category = st.selectbox("What is the category of Purpy?", ["Ecommerce", "Chat App", "Food Delivery", "Other"])
            built = st.text_input("Built With", value="React")
        else:
            built = st.text_input("Built With (e.g. React, Python)", value="React")
        if st.button("Start Interview"):
            if not proj:
                st.error("Enter project name")
            else:
                st.session_state.proj_name = proj
                st.session_state.proj_cat = category
                st.session_state.built_with = built
                if proj.lower() == "purpy" and category == "Ecommerce":
                    st.session_state.questions = [f"What did you build in {proj}?", f"What technologies did you use in {proj}?", "How does cart and wishlist work in your ecommerce?", "What was the hardest part in Purpy?", "How will you improve Purpy?"]
                elif proj.lower() == "purpy":
                    st.session_state.questions = [f"What did you build in {proj}?", "What technologies did you use?", "What was the hardest part?", "How will you improve it?"]
                else:
                    st.session_state.questions = [f"What did you build in {proj}?", "What technologies did you use?", "What was the hardest part?", "How will you improve it?"]
                st.session_state.q_index = 0
                st.session_state.feedback = ""
                st.success("Interview Started!")
    else:
        pdf = st.file_uploader("Upload PDF", type=["pdf"])
        if pdf is not None:
            st.success("PDF Uploaded!")
            st.session_state.proj_name = "PDF Project"
            st.session_state.proj_cat = "PDF"
            st.session_state.built_with = "React"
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
                qlow = q.lower()
                bw = st.session_state.built_with.lower()
                score = 0
                if "technologies" in qlow:
                    if bw in low or "react" in low or "javascript" in low or "python" in low or "streamlit" in low:
                        score = 8
                    else:
                        score = 2
                elif "what did you build" in qlow or "project about" in qlow:
                    if "ecommerce" in low or "login" in low or "cart" in low or "wishlist" in low or "app" in low or "built" in low or "react" in low:
                        score = 8 if len(ans.split()) >= 4 else 4
                    else:
                        score = 2
                elif "cart" in qlow:
                    if "cart" in low and "add" in low:
                        score = 8
                    else:
                        score = 3
                elif "wishlist" in qlow:
                    if "wishlist" in low or "save" in low:
                        score = 8
                    else:
                        score = 3
                elif "hardest" in qlow:
                    if "hard" in low or "problem" in low or "issue" in low or "login" in low or "cart" in low:
                        score = 7
                    else:
                        score = 3
                elif "improve" in qlow:
                    if "improve" in low or "add" in low or "will" in low:
                        score = 7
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
                st.session_state.chat.append(("q", q, ans, fb))
                st.session_state.q_index += 1
                st.session_state.ans_key += 1
                st.rerun()
    if st.session_state.feedback:
        st.success(st.session_state.feedback)
    st.subheader("History - Previous Questions")
    if st.session_state.history:
        if st.button("Clear History"):
            st.session_state.history = []
            st.rerun()
    for i, item in enumerate(st.session_state.history):
        st.write(f"{i+1}. Q: {item[0]}")
        st.write(f"Your Answer: {item[1]}")
        st.write(f"Feedback: {item[2]}")
        st.write("---")
    st.subheader("Chat Section")
    for idx, c in enumerate(st.session_state.chat):
        if c[0] == "q":
            st.write(f"AI: {c[1]}")
            st.write(f"You: {c[2]}")
            st.write(f"Feedback: {c[3]}")
        else:
            st.write(f"You: {c[1]}")
            st.write(f"AI: {c[2]}")
        if st.button(f"Remove {idx+1}"):
            st.session_state.chat.pop(idx)
            st.rerun()
        st.write("---")
    user_msg = st.chat_input("Ask doubt here...")
    if user_msg:
        msg = user_msg.lower()
        last_q = st.session_state.history[-1][0] if st.session_state.history else "No question yet"
        last_a = st.session_state.history[-1][1] if st.session_state.history else "No answer yet"
        proj = st.session_state.proj_name if st.session_state.proj_name else "my project"
        cat = st.session_state.proj_cat if st.session_state.proj_cat else "General"
        bw = st.session_state.built_with if st.session_state.built_with else "React"
        if "suggest answer" in msg or "get answer" in msg or "proper answer" in msg or "can i get" in msg:
            reply = f"Proper Answer for '{last_q}' : I built {proj} using {bw}. It is a {cat} project. It has login, cart, wishlist and chat features. Users can login with mail, add items to cart, and save items to wishlist. My answer was: {last_a}."
        elif "correct" in msg or "score" in msg:
            reply = f"For '{last_q}' : {st.session_state.feedback}. Proper Answer: In {proj}, I used {bw}. Example: User logs in, adds item to cart, and saves to wishlist."
        elif "login" in msg:
            reply = f"In {proj}, login means user enters name, mail and password. We save it in session and URL, so refresh will not logout."
        elif "cart" in msg:
            reply = f"In {proj} ecommerce, cart means user adds items to a list and can buy later. We store items in a list and show total price."
        elif "wishlist" in msg:
            reply = f"In {proj}, wishlist means user saves items for later. It is different from cart. Cart is for buying now, wishlist is for saving."
        elif "purpy" in msg:
            reply = f"Purpy is a {cat} project built with {bw}. It has login, cart, wishlist and chat pages."
        elif "react" in msg or "technologies" in msg or "built" in msg:
            reply = f"Technologies used in {proj} are {bw}. For Purpy, main technology is React with JavaScript."
        elif "project" in msg:
            reply = f"Your project {proj} is a {cat} project built with {bw}. Proper answer: What you built, How you built with {bw}, Why you built it. Last question: {last_q}. Your answer: {last_a}."
        else:
            reply = f"Answer for your doubt '{user_msg}' : In {proj} ({cat}) built with {bw}, for question '{last_q}', your answer '{last_a}' is saved in History. Proper answer is to explain with {bw}, login, cart and wishlist example in English."
        st.session_state.chat.append(("d", user_msg, reply))
        st.rerun()
