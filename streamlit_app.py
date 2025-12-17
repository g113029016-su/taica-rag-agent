import streamlit as st
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq

st.set_page_config(page_title="Taica RAG 智慧助理")
st.title("📚 AIGC 課程：手動檢索 RAG 專案")

with st.sidebar:
    api_key = st.text_input("輸入 Groq API Key", type="password")
    uploaded_file = st.file_uploader("上傳 PDF 文件", type="pdf")

if uploaded_file and api_key:
    # 儲存與讀取 PDF
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    loader = PyPDFLoader("temp.pdf")
    documents = loader.load()

    # 文字切分
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    texts = splitter.split_documents(documents)

    # 建立向量庫 (Embedding 模型)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(documents=texts, embedding=embeddings)

    # 設定 LLM
    llm = ChatGroq(temperature=0, groq_api_key=api_key, model_name="llama-3.3-70b-versatile")

    if user_input := st.chat_input("詢問文件內容..."):
        # --- 手動執行 RAG 邏輯 ---
        # 1. 檢索最相關的內容
        docs = vectorstore.similarity_search(user_input, k=3)
        context = "\n\n".join([d.page_content for d in docs])

        # 2. 手動組合 Prompt (符合影片提到的 RAG 原理)
        full_prompt = f"""請根據以下資料回答問題：
        資料內容：{context}
        使用者問題：{user_input}
        """

        # 3. 直接呼叫 LLM
        with st.chat_message("assistant"):
            response = llm.invoke(full_prompt)
            st.markdown(response.content)
            with st.expander("參考來源"):
                st.write(context)
else:
    st.info("請輸入 API Key 並上傳文件。")