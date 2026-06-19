# 🤖 Smart FAQ Assistant

A professional FAQ Chatbot built using Streamlit, TF-IDF, Cosine Similarity, and RapidFuzz.

The chatbot matches user questions with the most relevant FAQ and provides instant responses through a modern chat interface.

---

## 📌 Features

- Modern ChatGPT-style interface
- FAQ-based Question Answering
- Text Preprocessing
- TF-IDF Vectorization
- Cosine Similarity Matching
- RapidFuzz Fuzzy Matching
- Chat History
- Suggested Questions
- Clear Chat Option
- Responsive Streamlit UI

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-Learn
- RapidFuzz

---

## 📂 Project Structure

```text
chatbot_for_faqs/
│
├── app.py
├── faq_dataset.txt
├── requirements.txt
└── README.md
```

---

## 📊 Working

### Step 1: Load FAQ Dataset

The chatbot loads FAQs from:

```text
faq_dataset.txt
```

Example:

```text
What is your refund policy? - Refunds are available within 7 days of purchase.
How can I contact support? - Contact us at support@example.com.
```

---

### Step 2: Text Preprocessing

The text is cleaned by:

- Converting to lowercase
- Removing special characters
- Removing extra spaces

---

### Step 3: Vectorization

Questions are converted into numerical vectors using:

```python
TfidfVectorizer()
```

---

### Step 4: Similarity Matching

The chatbot finds the most relevant FAQ using:

- RapidFuzz Fuzzy Matching
- Cosine Similarity

---

### Step 5: Response Generation

The best matching answer is displayed as a chatbot response.

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/gangushivathmika/chatbot-for-faqs.git
```

### Navigate to Project Folder

```bash
cd chatbot-for-faqs
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

The application will start on:

```text
http://localhost:8501
```

---

## 💬 Sample Questions

Try asking:

- What is your refund policy?
- How can I contact support?
- What are your working hours?
- How do I track my order?
- Do you offer internships?

---

## 📷 Output

The chatbot displays:

- User Message
- Assistant Response
- Chat History
- Suggested Questions
- FAQ Statistics

---

## 🎯 Learning Outcomes

This project demonstrates:

- Natural Language Processing (NLP)
- Information Retrieval
- Text Similarity Matching
- Streamlit Application Development
- Chatbot Development

---

## 📄 License

This project is developed for educational and internship purposes.

---

## 👨‍💻 Author

Developed using Python, Streamlit, and NLP techniques.