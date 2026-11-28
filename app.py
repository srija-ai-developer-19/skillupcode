import streamlit as st
st.set_page_config(page_title="VivaAI", page_icon="🎤")
if "user" not in st.session_state:
    st.session_state.user = st.query_params.get("user", "")
if "mail" not in st.session_state:
    st.session_state.mail = st.query_params.get("mail", "")
if "chat" not in st.session_state:
    st.session_state.chat = []
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = ""
if "questions" not in st.session_state:
    st.session_state.questions = []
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
        st.session_state.chat = []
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
            st.write(f"Category selected: {category}. Interview will start based on {category}.")
        if st.button("Start Interview"):
            if not proj:
                st.error("Enter project name")
            else:
                if proj.lower() == "purpy" and category == "Ecommerce":
                    st.session_state.questions = [f"What did you build in {proj}?", "How does cart and wishlist work in your ecommerce?", "What was the hardest part in Purpy?", "How will you improve Purpy?"]
                elif proj.lower() == "purpy":
                    st.session_state.questions = [f"What did you build in {proj}?", f"How does chat work in your {category} app?", "What was the hardest part?", "How will you improve it?"]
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
        st.info(st.session_state.questions[st.session_state.q_index])
        if st.button("🎙️ Speak Question"):
            st.write("Voice: " + st.session_state.questions[st.session_state.q_index])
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
                st.session_state.chat.append((st.session_state.questions[st.session_state.q_index], ans, st.session_state.feedback))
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
        last_q = ""
        last_a = ""
        for it in reversed(st.session_state.chat):
            if len(it) == 3:
                last_q = it[0]
                last_a = it[1]
                break
        if "get answer" in msg or "proper answer" in msg or "can i get" in msg or msg.strip() == "answer":
            reply = f"Proper Answer for '{last_q}' : My project is an ecommerce application built in Python using Streamlit. It has login, cart, wishlist and chat features. Users can login with mail, add items to cart, save to wishlist. My answer was: {last_a}. Ila cheppu interview lo."
        elif "correct" in msg or "score" in msg or "above" in msg:
            reply = f"For '{last_q}' : {st.session_state.feedback}. Proper Answer: I built this project using Python and Streamlit. It has login, cart and wishlist. Example: User login chesi cart lo item add chestaru."
        elif "login" in msg:
            reply = "Login means user enters name, mail, password. We save in session_state and URL so refresh chesina login untundi."
        elif "cart" in msg:
            reply = "Cart means user adds items to list. We store in list and show total price. Example: Add to cart button click cheste item list lo add avuthundi."
        elif "wishlist" in msg:
            reply = "Wishlist means user saves items for later. It is separate from cart. Cart ante konadam, Wishlist ante save cheskovaadam."
        elif "purpy" in msg:
            reply = "Purpy is your ecommerce project. It has login, cart, wishlist, chat pages. Category Ecommerce."
        elif "python" in msg:
            reply = "Python is used for logic, login check, and interview questions logic in this project."
        elif "project" in msg:
            reply = f"Your project gurinchi proper answer: What you built, How you built, Why you built. Last question: {last_q}. Nee answer: {last_a}."
        else:
            reply = f"Doubt: {user_msg}. Daniki proper answer: {last_q} ki nuvvu cheppina {last_a} correct. Interview lo ila cheppu - I built this using Python, login undi, cart undi, wishlist undi."
        st.session_state.chat.append((user_msg, reply))
        st.rerun()
