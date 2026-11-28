 import streamlit as st
import urllib.parse

st.set_page_config(page_title="SkillUp Code", page_icon="💻", layout="centered")

# --- RED THEME ---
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
        overflow-x: auto;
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

# --- PERMANENT LOGIN SYSTEM ---
# Login ayithe URL lo save avuthundi, app close chesina malli open chesina login lo ne untav
params = st.query_params

if 'logged_in' not in st.session_state:
    if "email" in params and "name" in params:
        st.session_state.logged_in = True
        st.session_state.name = params["name"]
        st.session_state.email = params["email"]
        st.session_state.lang = params.get("lang", "Telugu + English")
    else:
        st.session_state.logged_in = False

if 'name' not in st.session_state:
    st.session_state.name = ""
if 'email' not in st.session_state:
    st.session_state.email = ""
if 'lang' not in st.session_state:
    st.session_state.lang = "Telugu + English"
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'progress' not in st.session_state:
    st.session_state.progress = 60

def do_login(name, email, lang):
    st.session_state.logged_in = True
    st.session_state.name = name
    st.session_state.email = email
    st.session_state.lang = lang
    # Permanent ga unchadaniki URL lo pettu
    st.query_params["name"] = name
    st.query_params["email"] = email
    st.query_params["lang"] = lang

def do_logout():
    st.session_state.logged_in = False
    st.session_state.name = ""
    st.session_state.email = ""
    st.session_state.messages = []
    st.query_params.clear()

# --- AI TUTOR BRAIN - STEP BY STEP ---
def get_tutor_reply(user_text, user_lang_pref):
    text = user_text.lower().strip()
    
    # Language detect cheyyi - nuvvu Telugu lo adigithe Telugu+English, English lo adigithe English
    is_telugu_input = any(word in text for word in ["enti", "ela", "cheppu", "kavali", "ela cheyyali", "ante", "emiti", "ela chestaru"])
    use_telugu = (user_lang_pref == "Telugu + English") or is_telugu_input

    def t(en, te):
        return te if use_telugu else en

    if "variable" in text:
        return t(
            """**What is a Variable? - Step by Step**

**Step 1: Meaning**
A variable is a box with a name. You store a value in it.

**Step 2: Example**
```python
name = "Rahul"
age = 20
print(name, age)
