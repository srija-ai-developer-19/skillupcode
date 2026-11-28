import streamlit as st
import streamlit.components.v1 as components
import time
import io
try:
    from PyPDF2 import PdfReader
except:
    PdfReader = None
try:
    import fitz
except:
    fitz = None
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
if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""
if "pdf_id" not in st.session_state:
    st.session_state.pdf_id = ""
def speak(text):
    safe = text.replace("'", "")
    components.html(f"<script>window.speechSynthesis.speak(new SpeechSynthesisUtterance('{safe}'))</script>", height=0)
def clear_all():
    st.session_state.history = []
    st.session_state.chat = []
    st.session_state.q_index = 0
    st.session_state.feedback = ""
    st.session_state.questions = []
    st.session_state.pdf_text = ""
    st.session_state.pdf_id = ""
    st.session_state.ans_key += 1
def read_pdf_strong(file):
    text = ""
    try:
        data = file.getvalue()
    except:
        try:
            file.seek(0)
            data = file.read()
            file.seek(0)
        except:
            data = b""
    if not data:
        return text
    if fitz is not None:
        try:
            doc = fitz.open(stream=data, filetype="pdf")
            for page in doc:
                text += page.get_text() + " "
        except:
            pass
    if len(text.strip()) < 20 and PdfReader is not None:
        try:
            reader = PdfReader(io.BytesIO(data))
            for page in reader.pages:
                try:
                    t = page.extract_text()
                    if t:
                        text += t + " "
                except:
                    pass
        except:
            pass
    return " ".join(text.split())[:6000]
def get_pdf_project_info():
    txt = st.session_state.pdf_text.lower()
    info = {"name": st.session_state.proj_name, "cat": "Ecommerce", "tech": "React", "features": "login, cart, wishlist and chat"}
    if "purpy" in txt or "purpy" in st.session_state.proj_name.lower():
        info["name"] = "Purpy"
        info["cat"] = "Ecommerce"
        info["tech"] = "React"
        info["features"] = "login, cart, wishlist and chat"
    if "ecommerce" in txt or "e-commerce" in txt or "shopping" in txt:
        info["cat"] = "Ecommerce"
    if "react" in txt:
        info["tech"] = "React"
    if "python" in txt:
        info["tech"] = "React + Python"
    return info
def pdf_points():
    txt = st.session_state.pdf_text
    if txt and len(txt) > 20:
        return " ".join(txt.split())[:400]
    info = get_pdf_project_info()
    return f"{info['name']} is a {info['cat']} project built with {info['tech']}. Features are {info['features']}."
def get_proper_answer(last_q, proj, cat, bw):
    lq = last_q.lower()
    info = get_pdf_project_info()
    real_proj = info["name"] if st.session_state.last_method == "Upload PDF" else proj
    real_cat = info["cat"] if st.session_state.last_method == "Upload PDF" else cat
    real_bw = info["tech"] if st.session_state.last_method == "Upload PDF" else bw
    pdf_info = pdf_points()
    pdf_line = f" Based on your PDF project details: {pdf_info}."
    if "technologies" in lq:
        return f"I used {real_bw} to build {real_proj}. The main technology is React with JavaScript. React is used for UI pages like login, cart, wishlist and chat. JavaScript is used for button clicks, form validation and page changes. I chose {real_bw} because it is fast for building interactive interfaces.{pdf_line}"
    elif "hardest" in lq:
        return f"The hardest part in {real_proj} was login session and cart logic. After login, on refresh the user was logged out because session was not saved properly. In cart, when an item was added the total price was not calculated correctly. I solved this issue using React state, props and proper session handling.{pdf_line}"
    elif "improve" in lq:
        return f"I will improve {real_proj} by adding payment gateway, order history, search filter, sorting and database. With a database, cart and wishlist will be saved permanently for every user. I will also add admin panel and better UI.{pdf_line}"
    elif "cart" in lq:
        return f"In {real_proj}, cart means the user clicks Add to Cart and the item goes to the cart list. On the cart page we calculate the total price based on quantity and item price. User can increase quantity, remove item, and finally click Buy to place the order.{pdf_line}"
    elif "wishlist" in lq:
        return f"In {real_proj}, wishlist means the user saves an item for later purchase. When the user clicks the wishlist button, the item is saved in the wishlist list. It is different from cart because cart is for buying now and wishlist is for saving for later.{pdf_line}"
    elif "what did you build" in lq or "project about" in lq:
        return f"I built {real_proj}. It is a {real_cat} project built with {real_bw}. It has {info['features']}. The user logs in with mail and password, browses items, adds items to cart, saves items to wishlist, and can chat. The main goal is to provide a simple and fast user experience.{pdf_line}"
    else:
        return f"In {real_proj}, I built it with {real_bw}. It is a {real_cat} project. Main features are {info['features']}. I used {real_bw} for UI and logic, and I focused on clean design and smooth navigation.{pdf_line}"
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
                st.session_state.pdf_text = ""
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
        if pdf is None:
            if st.session_state.questions or st.session_state.history or st.session_state.pdf_text:
                clear_all()
                st.rerun()
        else:
            pid = pdf.name + str(pdf.size)
            if st.session_state.pdf_id != pid:
                text = read_pdf_strong(pdf)
                st.session_state.pdf_text = text
                st.session_state.pdf_id = pid
                st.session_state.history = []
                st.session_state.chat = []
                st.session_state.q_index = 0
                st.session_state.feedback = ""
            info = get_pdf_project_info()
            st.session_state.proj_name = info["name"]
            st.session_state.proj_cat = info["cat"]
            st.session_state.built_with = info["tech"]
            st.session_state.questions = [f"What did you build in {info['name']}?", f"What technologies did you use in {info['name']}?", "How does cart and wishlist work in your project?", "What was the hardest part?", "How will you improve it?"]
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
        last_a = st.session_state.history[-1][1] if st.session_state.history else "No answer yet"
        proj = st.session_state.proj_name if st.session_state.proj_name else "my project"
        cat = st.session_state.proj_cat if st.session_state.proj_cat else "General"
        bw = st.session_state.built_with if st.session_state.built_with else "React"
        proper = get_proper_answer(last_q, proj, cat, bw)
        pdf_info = pdf_points()
        if msg in ["answer", "correct answer", "proper answer", "suggest answer", "get answer"] or "correct answer" in msg or "proper answer" in msg or "suggest answer" in msg:
            reply = f"Proper Answer for '{last_q}' : {proper}"
        elif "login" in msg:
            reply = f"In {proj}, login means the user enters name, mail and password. We save it in session and URL, so on refresh the user will not be logged out. It is built with {bw}. From your PDF project: {pdf_info}"
        elif "cart" in msg:
            reply = f"In {proj}, cart means the user adds items to a list and can buy later. We store items in a list and show the total price. It is built with {bw}. From your PDF project: {pdf_info}"
        elif "wishlist" in msg:
            reply = f"In {proj}, wishlist means the user saves items for later. Cart is for buying now, wishlist is for saving. It is built with {bw}. From your PDF project: {pdf_info}"
        elif "purpy" in msg:
            reply = f"Purpy is a {cat} project built with {bw}. It has login, cart, wishlist and chat pages. The main technology is React. From your PDF project: {pdf_info}"
        elif "react" in msg or "technologies" in msg or "built" in msg or "javascript" in msg:
            reply = f"The technologies used in {proj} are {bw}. For Purpy, the main technology is React with JavaScript. React is for UI and JavaScript is for logic. From your PDF project: {pdf_info}"
        elif "hardest" in msg:
            reply = f"The hardest part in {proj} was login session and cart logic. I solved it using React state and props. From your PDF project: {pdf_info}"
        elif "improve" in msg:
            reply = f"I will improve {proj} by adding payment gateway, search filter and database. From your PDF project: {pdf_info}"
        elif "project" in msg:
            reply = f"Your project {proj} is a {cat} project built with {bw}. {proper}"
        else:
            reply = f"Answer for '{user_msg}' : In {proj} ({cat}) built with {bw}, this is related to your PDF project. Last question was '{last_q}'. Your answer was '{last_a}'. Proper answer is: {proper}"
        st.session_state.chat.append(("d", user_msg, reply))
        st.rerun()
