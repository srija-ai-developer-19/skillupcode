import streamlit as st
import random

st.set_page_config(page_title="SkillUp AI", page_icon="🚀", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #0f172a; color: white; }
    .card { background: #1e293b; padding: 20px; border-radius: 16px; margin-bottom: 15px; border: 1px solid #334155; }
    .title { color: #f43f5e; font-size: 32px; font-weight: bold; }
    .stButton>button { background-color: #e11d48; color: white; border-radius: 10px; font-weight: bold; width: 100%; }
    .stTextInput, .stTextArea, .stSelectbox { border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

params = st.query_params
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = "name" in params
    st.session_state.name = params.get("name", "")
    st.session_state.lang = params.get("lang", "Telugu + English")
if 'messages' not in st.session_state:
    st.session_state.messages = []

def tutor_reply(q, lang):
    q = q.lower()
    telugu = (lang == "Telugu + English") or any(w in q for w in ["enti", "ela", "cheppu"])
    if "variable" in q:
        return "Step 1: Variable ante box laaga baabu.\nStep 2: `name = 'Rahul'` ante box lo value pettamu.\nStep 3: `print(name)` ante box ni screen meeda chupinchu.\nTry cheyyi: `city = 'Rajahmundry'`" if telugu else "Step 1: Variable is a named box.\nStep 2: `name = 'Rahul'` stores value.\nStep 3: `print(name)` displays it.\nTry: `city = 'Rajahmundry'`"
    if "sql" in q or "select" in q:
        return "Step 1: SELECT ante data teesukovatam.\nStep 2: `SELECT name FROM students;`\nStep 3: WHERE pette condition add avuthundi.\nExample: `SELECT name FROM students WHERE age > 18;`" if telugu else "Step 1: SELECT gets data.\nStep 2: `SELECT name FROM students;`\nStep 3: WHERE adds condition."
    if "loop" in q:
        return "Step 1: Loop malli malli pani chestundi.\nStep 2: `for i in range(3): print(i)`\nOutput: 0,1,2" if telugu else "Step 1: Loop repeats work.\nStep 2: `for i in range(3): print(i)`"
    if "html" in q:
        return "Step 1: HTML structure.\nStep 2: `<h1>Hello</h1>` heading.\nStep 3: `<p>Text</p>` paragraph." if telugu else "Step 1: HTML is structure.\nStep 2: `<h1>` heading, `<p>` paragraph."
    return "Nenu step by step cheptha. Ila adugu: variable enti, SQL SELECT enti, loop enti, HTML enti. Nee language lone reply istha." if telugu else "Ask step by step: What is variable? What is SQL SELECT? What is loop?"

if not st.session_state.logged_in:
    st.markdown('<div class="card" style="text-align:center;">', unsafe_allow_html=True)
    st.markdown('<h1 class="title">🚀 SkillUp AI</h1>', unsafe_allow_html=True)
    st.write("Learn Coding with AI - Python, SQL, HTML, CSS, JavaScript")
    st.markdown('</div>', unsafe_allow_html=True)
    with st.container():
        st.subheader("Create Account / Login")
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        pwd = st.text_input("Password", type="password")
        lang = st.selectbox("Tutor Language", ["Telugu + English", "English Only"])
        if st.button("Enter SkillUp AI"):
            if name and email and pwd:
                st.session_state.logged_in = True
                st.session_state.name = name
                st.session_state.lang = lang
                st.query_params["name"] = name
                st.query_params["lang"] = lang
                st.success("Account created successfully.")
                st.rerun()
            else:
                st.error("Please fill in all fields.")
else:
    c1, c2 = st.columns([4,1])
    with c1:
        st.markdown(f"### Welcome, {st.session_state.name} 🚀")
        st.write("AI Coding Tutor - No Stress, Step by Step")
    with c2:
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.query_params.clear()
            st.rerun()

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🤖 AI Tutor", "🛠️ SQL Builder", "💡 Project Ideas", "🧪 Quiz", "📄 Resume Builder"])

    with tab1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        for m in st.session_state.messages:
            with st.chat_message(m["role"]):
                st.write(m["content"])
        q = st.chat_input("Adugu: variable enti? / What is SQL?")
        if q:
            st.session_state.messages.append({"role":"user","content":q})
            st.session_state.messages.append({"role":"assistant","content":tutor_reply(q, st.session_state.lang)})
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("SQL Query Builder")
        table = st.text_input("Table Name", "students")
        col = st.text_input("Column Name", "name")
        cond = st.text_input("Condition (optional)", "age > 18")
        if st.button("Generate SQL"):
            query = f"SELECT {col} FROM {table}"
            if cond:
                query += f" WHERE {cond}"
            query += ";"
            st.code(query)
            st.success("Query generated successfully.")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Resume Project Idea Generator")
        level = st.selectbox("Your Level", ["Beginner - 1 hour", "Intermediate - 2 hours"])
        domain = st.selectbox("Domain", ["Python", "SQL", "Web"])
        if st.button("Generate Project Idea"):
            ideas = ["AI Study Planner App", "Student Marks Analyzer with SQL", "Portfolio Website with Contact Form", "Quiz App with Leaderboard", "Expense Tracker"]
            idea = random.choice(ideas)
            st.success(f"Your Project: {idea}")
            st.write("Resume lo ila rayi: Built SkillUp AI using Python Streamlit - AI tutor, SQL builder, quiz generator.")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab4:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Quick Quiz")
        st.write("Q1. Python lo variable ela create chestham?")
        ans = st.radio("Select answer", ["name = 'Rahul'", "print name", "variable name"], index=None)
        if st.button("Submit Quiz"):
            if ans == "name = 'Rahul'":
                st.success("Correct! 10 Points")
                st.balloons()
            else:
                st.error("Wrong. Correct answer: name = 'Rahul'")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab5:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Resume Bullet Generator")
        skill = st.text_input("Your Skills", "Python, SQL, Streamlit")
        if st.button("Generate Resume Points"):
            st.code(f"• Built SkillUp AI - AI-powered coding tutor using Python & Streamlit\n• Skills: {skill}\n• Features: Step-by-step tutor, SQL builder, quiz engine")
            st.success("Copy chesi resume lo pettu.")
        st.markdown('</div>', unsafe_allow_html=True)
