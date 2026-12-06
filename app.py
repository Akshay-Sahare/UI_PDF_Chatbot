import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
st.title("📄 Chat with Your PDF (RAG App)")

# 1. File Uploader in Web UI
uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

if uploaded_file:
    # Save uploaded file temporarily so PyPDFLoader can read it
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    # 2. Load, Split, Embed & Create Retriever
    docs = PyPDFLoader("temp.pdf").load()
    splits = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)
    vectorstore = FAISS.from_documents(splits, GoogleGenerativeAIEmbeddings(model="gemini-embedding-001"))

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    # 3. Build RAG Chain
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

    prompt = ChatPromptTemplate.from_template("Answer ONLY from context:\n{context}\n\nQuestion: {question}")
    rag_chain = (
        {"context": retriever | (lambda d: "\n\n".join(x.page_content for x in d)), "question": RunnablePassthrough()}

        | prompt | llm | StrOutputParser()
    )

    # 4. Question Input Box & Answer Display
    question = st.text_input("Ask a question from your PDF:")
    if question:
        with st.spinner("Searching PDF..."):
            st.write("### Answer:")
            st.write(rag_chain.invoke(question))
