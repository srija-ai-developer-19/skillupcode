import streamlit as st

st.set_page_config(page_title="SkillUp Code", page_icon="💻", layout="centered")

# --- RED THEME DESIGN ---
st.markdown("""
<style>
    .main { background-color: #fff5f5; }
    .stApp { background-color: #fff5f5; }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin-bottom: 15px;
        border-left: 6px solid #dc2626;
    }
    .red-title { color: #dc2626; font-weight: bold; font-size: 24px; }
    .progress-text { color: #dc2626; font-weight: bold; }
    .code-box {
        background-color: #1e293b;
        color: #f8fafc;
        padding: 15px;
        border-radius: 12px;
        font-family: monospace;
    }
    div.stButton > button {
        background-color: #dc2626;
        color: white;
        border-radius: 12px;
        font-weight: bold;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# --- SESSION ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'name' not in st.session_state:
    st.session_state.name = ""

# --- SIGNUP / LOGIN PAGE ---
if not st.session_state.logged_in:
    st.markdown('<div class="card" style="text-align:center;">', unsafe_allow_html=True)
    st.markdown('<div style="font-size:50px;">💻</div>', unsafe_allow_html=True)
    st.markdown('<h1 class="red-title">SkillUp Code</h1>', unsafe_allow_html=True)
    st.write("Learn. Code. Grow. - Anni Languages Oke Chota")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Create Account - Signup Cheyyi baabu")
    name = st.text_input("Full Name - Peru")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    lang = st.selectbox("Language", ["Telugu + English", "English Only"])
    
    if st.button("Create Account - Join Avvu"):
        if name and email and password:
            st.session_state.logged_in = True
            st.session_state.name = name
            st.rerun()
        else:
            st.error("Anni fill cheyyi baabu!")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.info("Already account unda baabu? Paina details fill chesi Create Account nokku baabu, appude login avuthav baabu.")

# --- HOME PAGE - NUVVU PAMPINA IMAGE LAANE ---
else:
    # Top Bar
    col1, col2 = st.columns([3,1])
    with col1:
        st.markdown(f"### Namaste, {st.session_state.name} 🙏")
        st.write("AI Coding Tutor")
    with col2:
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.rerun()

    # Today's Progress
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<span class="progress-text">Today\'s Progress</span> &nbsp; <span style="float:right; font-weight:bold;">60%</span>', unsafe_allow_html=True)
    st.progress(60)
    st.markdown('</div>', unsafe_allow_html=True)

    # Today's Lesson
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📘 Today's Lesson: Python Variables")
    st.write("Variable ante oka box laaga baabu. Daanilo value store chestham baabu.")
    
    st.markdown("""
    <div class="code-box">
    name = "Rahul"<br>
    age = 20<br>
    print(name, age)
    </div>
    """, unsafe_allow_html=True)
    
    st.write("**Line by line ardham chesukundham baabu:**")
    st.write("**Line 1:** `name = \"Rahul\"` - name ane variable lo Rahul ani pettamu baabu")
    st.write("**Line 2:** `age = 20` - age ane variable lo 20 ani pettamu baabu")
    st.write("**Line 3:** `print(name, age)` - screen meeda chupinchu baabu")
    st.markdown('</div>', unsafe_allow_html=True)

    # Try Yourself
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("✍️ Try Yourself baabu")
    user_code = st.text_area("Ikkada code rasi chudu baabu", "x = 10\ny = 20\nprint(x + y)", height=100)
    if st.button("▶️ Run Code"):
        st.success("Output: 30 - Correct baabu! Super!")
        st.balloons()
    st.markdown('</div>', unsafe_allow_html=True)

    # Bottom Menu
    st.markdown("---")
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.button("📘 Lesson")
    with m2:
        st.button("✍️ Practice")
    with m3:
        st.button("🧪 Quiz")
    with m4:
        st.button("👤 Profile")

    st.caption("SkillUp Code - Learn. Code. Grow.")
