import streamlit as st
import streamlit.components.v1 as components
import time
st.set_page_config(page_title="VivaAI", page_icon="🎤")
if "page" not in st.session_state:
    st.session_state.page = "splash"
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
def get_proper_answer(last_q, proj, cat, bw):
    lq = last_q.lower()
    if "technologies" in lq:
        return f"I used {bw} to build {proj}. For Purpy, the main technology is React with JavaScript. React is used for UI pages like login, cart, wishlist and chat. JavaScript is used for button clicks and page changes."
    elif "hardest" in lq:
        return f"The hardest part in {proj} was login session and cart logic. After login, refresh chesina logout avuthundi. Cart lo item add chesina price correct ga ravaledu. I solved it using React state and props."
    elif "improve" in lq:
        return f"I will improve {proj} by adding payment gateway, order history, search filter and database. Database unte cart and wishlist permanently save avuthayi."
    elif "cart" in lq:
        return f"In {proj}, cart means user clicks Add to Cart and item goes to cart list. Cart page lo total price calculate chestamu. Buy button click chesina order place avuthundi."
    elif "wishlist" in lq:
        return f"In {proj}, wishlist means user saves item for later. Wishlist button click chesina item wishlist list lo save avuthundi. Cart nunchi vere, idi buy cheyadaniki kaadu."
    elif "what did you build" in lq or "project about" in lq:
        return f"I built {proj}. It is a {cat} project built with {bw}. It has login, cart, wishlist and chat features. User logs in with mail, adds items to cart, and saves items to wishlist."
    else:
        return f"In {proj}, I built it with {bw}. It is a {cat} project. Main features are login, cart and wishlist. I used {bw} for UI and logic."
if st.session_state.page == "splash":
    st.title("🎤 VivaAI Mock Interviewer")
    st.subheader("Welcome to VivaAI")
    st.write("Practice your project interview here.")
    st.write("Choose Project Name or Upload PDF.")
    components.html("<div id='t' style='font-size:20px'>15</div><script>let s=15;let i=setInterval(()=>{s=s-1;document.getElementById('t').innerText=s;if(s<=0){clearInterval(i)}},1000)</script>", height=50)
    time.sleep(15)
    st.session_state.page = "login"
    st.rerun()
if not st.session_state.user:
    st.session_state.page = "login"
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
            st.session_state.page = "main"
            st.rerun()
else:
    st.sidebar.title("My Details")
    st.sidebar.write(f"Welcome, {st.session_state.user}")
    st.sidebar.write(f"Mail: {st.session_state.mail}")
    if st.sidebar.button("Logout"):
        st.session_state.user = ""
        st.session_state.mail = ""
        clear_all()
        st.session_state.last_method = ""
        st.session_state.page = "splash"
        st.query_params.clear()
        st.rerun()
    st.title("🎤 VivaAI Mock Interviewer")
    method = st.radio("Choose Method", ["Project Name", "Upload PDF"])
    if st.session_state.last_method and st.session_state.last_method != method:
        clear_all()
    st.session_state.last_method = method
    proj = ""
    category = ""
    built = "React"
    tech_options = ["React", "Python", "React + Python", "Java", "Flutter", "HTML + CSS + JavaScript", "Other"]
    if method == "Project Name":
        proj = st.text_input("Project Name")
        if proj and proj.lower() == "purpy":
            category = st.selectbox("What is the category of Purpy?", ["Ecommerce", "Chat App", "Food Delivery", "Other"])
            built = st.selectbox("Built With", tech_options, index=0)
        else:
            built = st.selectbox("Built With", tech_options, index=0)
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
                    if bw in low or "react" in low or "javascript" in low or "python" in low or "streamlit" in low or "java" in low or "flutter" in low:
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
        msg = user_msg.lower().strip()
        last_q = st.session_state.history[-1][0] if st.session_state.history else "No question yet"
        proj = st.session_state.proj_name if st.session_state.proj_name else "my project"
        cat = st.session_state.proj_cat if st.session_state.proj_cat else "General"
        bw = st.session_state.built_with if st.session_state.built_with else "React"
        proper = get_proper_answer(last_q, proj, cat, bw)
        if msg in ["answer", "correct answer", "proper answer", "suggest answer", "get answer"] or "correct answer" in msg or "proper answer" in msg or "suggest answer" in msg:
            reply = f"Proper Answer for '{last_q}' : {proper}"
        elif "login" in msg:
            reply = f"In {proj}, login means user enters name, mail and password. We save it in session and URL, so refresh will not logout. It is built with {bw}."
        elif "cart" in msg:
            reply = f"In {proj}, cart means user adds items to a list and can buy later. We store items in a list and show total price. Built with {bw}."
        elif "wishlist" in msg:
            reply = f"In {proj}, wishlist means user saves items for later. Cart is for buying now, wishlist is for saving. Built with {bw}."
        elif "purpy" in msg:
            reply = f"Purpy is a {cat} project built with {bw}. It has login, cart, wishlist and chat pages. Main technology is React."
        elif "react" in msg or "technologies" in msg or "built" in msg or "javascript" in msg:
            reply = f"Technologies used in {proj} are {bw}. For Purpy, main technology is React with JavaScript. React for UI, JavaScript for logic."
        elif "hardest" in msg:
            reply = f"The hardest part in {proj} was login session and cart logic. I solved it using React state and props."
        elif "improve" in msg:
            reply = f"I will improve {proj} by adding payment gateway, search filter and database."
        elif "project" in msg:
            reply = f"Your project {proj} is a {cat} project built with {bw}. {proper}"
        else:
            reply = f"Answer for '{user_msg}' : In {proj} ({cat}) built with {bw}, this is related to your project. Last question was '{last_q}'. Proper answer is: {proper}"
        st.session_state.chat.append(("d", user_msg, reply))
        st.rerun()
