import streamlit as st
from deep_translator import GoogleTranslator

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Main Background */
.main {
    background-color: #0E1117;
}

/* Title */
.title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: #00BFFF;
    margin-bottom: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #A0A0A0;
    font-size: 18px;
    margin-bottom: 30px;
}

/* Text Area */
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border-radius: 15px;
    border: 2px solid #00FFD1 !important;
    padding: 12px;
    font-size: 16px;
}

/* Select Box */
.stSelectbox div[data-baseweb="select"] {
    background-color: white !important;
    color: black !important;
    border-radius: 10px;
}

/* Translate Button */
div.stButton > button {
    display: block;
    margin: 0 auto;
    background: linear-gradient(90deg, #00FFD1, #00BFFF);
    color: black;
    font-size: 18px;
    font-weight: bold;
    border-radius: 12px;
    border: none;
    padding: 12px 40px;
    transition: 0.3s;
}

/* Button Hover */
div.stButton > button:hover {
    transform: scale(1.05);
    color: white;
}

/* Result Box */
.result-box {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    border-left: 5px solid #00FFD1;
    margin-top: 25px;
    color: black;
    font-size: 20px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
}
/* Footer */
.footer {
    text-align: center;
    margin-top: 30px;
    color: #A0A0A0;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown(
    '<div class="title">🌍 AI Language Translator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Translate text instantly into multiple languages</div>',
    unsafe_allow_html=True
)

# ---------------- TEXT INPUT ----------------
text = st.text_area("✍ Enter Text")

# ---------------- LANGUAGES ----------------
languages = {
    "Arabic": "ar",
    "Bengali": "bn",
    "Chinese": "zh-CN",
    "French": "fr",
    "German": "de",
    "Greek": "el",
    "Hindi": "hi",
    "Italian": "it",
    "Japanese": "ja",
    "Kannada": "kn",
    "Korean": "ko",
    "Malayalam": "ml",
    "Marathi": "mr",
    "Portuguese": "pt",
    "Russian": "ru",
    "Spanish": "es",
    "Tamil": "ta",
    "Telugu": "te",
    "Thai": "th",
    "Turkish": "tr",
    "Urdu": "ur"
}

choice = st.selectbox(
    "🌐 Select Language",
    sorted(languages.keys())
)

# ---------------- BUTTON ----------------
st.write("")

left, center, right = st.columns([1,1,1])

with center:
    translate = st.button("🚀 Translate", use_container_width=True)

# ---------------- TRANSLATION ----------------
if translate:

    if text.strip() != "":

        translated = GoogleTranslator(
            source='auto',
            target=languages[choice]
        ).translate(text)

        st.markdown(
            f"""
            <div class="result-box">
                ✅ <b>Translated Text:</b><br><br>
                {translated}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("⚠ Please enter some text")

# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">Powered by Streamlit & Deep Translator</div>',
    unsafe_allow_html=True
)
