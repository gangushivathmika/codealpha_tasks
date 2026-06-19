import streamlit as st
import pandas as pd
import re
import time

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from rapidfuzz import fuzz

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart FAQ Assistant",
    page_icon="🤖",
    layout="wide"
)
    
# ---------------- CSS ----------------
st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp{
    background-color:#F8FAFC;
}

.main-title{
    text-align:center;
    font-size:42px;
    font-weight:700;
    color:#111827;
    margin-bottom:5px;
}

.sub-title{
    text-align:center;
    color:#6B7280;
    margin-bottom:25px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD FAQ DATA ----------------
faq_pairs = []

with open("faq_dataset.txt", "r", encoding="utf-8") as file:

    for line in file:

        if " - " in line:

            question, answer = line.split(" - ", 1)

            faq_pairs.append({
                "question": question.strip(),
                "answer": answer.strip()
            })

data = pd.DataFrame(faq_pairs)

# ---------------- PREPROCESS ----------------
def preprocess(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9\\s]', '', text)

    text = re.sub(r'\\s+', ' ', text)

    return text.strip()

data["clean_question"] = data["question"].apply(preprocess)

# ---------------- TF-IDF ----------------
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(
    data["clean_question"]
)

# ---------------- CHATBOT ----------------
def chatbot_response(query):

    query = preprocess(query)

    # Fuzzy Match
    best_fuzzy_score = 0
    best_fuzzy_index = 0

    for idx, question in enumerate(data["clean_question"]):

        score = fuzz.ratio(query, question)

        if score > best_fuzzy_score:

            best_fuzzy_score = score
            best_fuzzy_index = idx

    if best_fuzzy_score >= 80:

        return data["answer"].iloc[best_fuzzy_index]

    # Cosine Similarity
    query_vector = vectorizer.transform([query])

    similarity = cosine_similarity(
        query_vector,
        X
    )

    best_score = similarity.max()

    best_index = similarity.argmax()

    if best_score < 0.20:

        return """
I couldn't find a relevant answer.

Try asking about:

• Refund Policy
• Contact Support
• Working Hours
• Order Tracking
"""

    return data["answer"].iloc[best_index]

# ---------------- SESSION ----------------
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content":
            "👋 Hello! I'm your Smart FAQ Assistant. Ask me anything."
        }
    ]

# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.title("🤖 FAQ Assistant")

    st.markdown("---")

    st.metric(
        "FAQs Loaded",
        len(data)
    )

    st.metric(
        "Messages",
        len(st.session_state.messages)
    )

    st.markdown("---")

    st.subheader("💡 Suggested Questions")

    st.caption("What is your refund policy?")
    st.caption("How can I contact support?")
    st.caption("What are your working hours?")
    st.caption("How do I track my order?")

    st.markdown("---")

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content":
                "👋 Hello! I'm your Smart FAQ Assistant. How can i help you?."
            }
        ]

        st.rerun()

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">🤖 Smart FAQ Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Your professional assistant for quick answers</div>',
    unsafe_allow_html=True
)

# ---------------- DISPLAY CHAT ----------------
for message in st.session_state.messages:

    avatar = "🤖" if message["role"] == "assistant" else "👤"

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------
query = st.chat_input(
    "Type your question here..."
)

if query:

    # User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    # Assistant Response
    with st.chat_message(
        "assistant",
        avatar="🤖"
    ):

        with st.spinner("Thinking..."):

            time.sleep(1)

            answer = chatbot_response(query)

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()