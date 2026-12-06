# 📄 Chat with Your PDF (RAG Web App)

A simple, interactive web application that lets you upload any PDF document and ask questions about its content. Built using **Streamlit**, **LangChain**, and **Google Gemini**, this project uses Retrieval-Augmented Generation (RAG) to provide accurate answers strictly based on the uploaded file—avoiding made-up responses.

---

## ✨ Key Features

- **Easy PDF Upload:** Upload any PDF document directly through a clean browser interface.
- **Smart Text Chunking:** Breaks large documents into smaller, overlapping pieces so context is never lost.
- **Fast Semantic Search:** Uses Google Gemini embeddings and **FAISS** to quickly find the most relevant sections of your PDF.
- **Grounded Answers:** Instructs the AI to answer *only* from the provided document, preventing hallucinations.

---

## 🛠️ Tech Stack

- **Frontend / UI:** Streamlit
- **Orchestration Framework:** LangChain (`langchain-core`, `langchain-community`, `langchain-text-splitters`)
- **LLM & Embeddings:** Google Gemini (`gemini-3.5-flash-lite` & `gemini-embedding-001`)
- **Vector Database:** FAISS (`faiss-cpu`)
- **PDF Parsing:** PyPDF
- **Environment Management:** `python-dotenv`

---

## ⚙️ How It Works

1. **Upload:** You upload a PDF file via the Streamlit interface.
2. **Process & Split:** The app reads the text using `PyPDFLoader` and splits it into 1,000-character chunks (with a 200-character overlap) using `RecursiveCharacterTextSplitter`.
3. **Embed & Store:** Each chunk is converted into numerical vectors using `gemini-embedding-001` and stored locally in a **FAISS** vector store.
4. **Retrieve & Answer:** When you ask a question, FAISS fetches the top 3 matching chunks, and `gemini-3.5-flash-lite` generates a clear answer based strictly on that context.

---

## 🚀 Getting Started (Run Locally)

Follow these steps to set up and run the project on your own machine:

### 1. Clone the Repository
```bash
git clone <your-github-repo-url>
cd <your-repo-folder-name>
```

### 2. Create and Activate a Virtual Environment
**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Your API Key
Create a `.env` file in the root directory of the project and add your Google Gemini API key:
```env
GOOGLE_API_KEY="your_google_gemini_api_key_here"
```

### 5. Run the Application
```bash
streamlit run app.py
```
Once started, open the local URL shown in your terminal (usually `http://localhost:8501`) in your browser.

---

## 📂 Project Structure

```text
├── app.py              # Main Streamlit & LangChain RAG application
├── requirements.txt    # Project dependencies
├── .gitignore          # Ignores venv, .env, and temporary PDF files
└── README.md           # Project documentation
```

---

## 💡 Future Improvements

- Add `@st.cache_resource` to cache the FAISS vector store so the PDF doesn't re-index on every new question.
- Add chat history memory so users can ask follow-up questions naturally.
