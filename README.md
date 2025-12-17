# 📚 校園規範智慧諮詢助理 (RAG-based Agent)

本專案為 **Taica AIGC 課程** 之深度學習專題實作。透過 **檢索增強生成 (Retrieval-Augmented Generation, RAG)** 技術，結合向量資料庫與大型語言模型 (LLM)，建立一個能精準回答特定 PDF 文件內容的智慧 Agent。

## 🚀 成果連結
* **Streamlit App:** https://taica-rag-agent-kul5pnvvdsp8ojmht46nnj.streamlit.app/
* **GitHub Repo:** https://github.com/g113029016-su/taica-rag-agent.git

## 📝 專案摘要 (Abstract)
本實作開發一個能針對特定 PDF 文件進行智慧諮詢的 AI Agent。核心目標是解決 LLM 在面對非公開或特定領域知識時產生的「幻覺」問題。

系統流程遵循 RAG 標準架構：
1. **資料處理**：利用 `PyPDFLoader` 載入文件，並透過 `RecursiveCharacterTextSplitter` 將文本切分為小塊 (Chunks)。
2. **向量化**：使用 Hugging Face 的開源 Embedding 模型將文字轉化為向量，存儲於 Chroma 向量資料庫。
3. **檢索與生成**：當提問時，系統會先比對相似度 (Similarity Search) 提取相關文本內容，再動態注入提示詞 (Prompt)，由 Groq 平台的 Llama-3.1 模型生成準確回答。

[Image of RAG architecture including document loading, vector storage, manual context retrieval, and LLM output]

## 🛠️ 技術棧 (Tech Stack)
* **LLM:** Groq Llama-3.1-8b-instant (免費 API 方案)
* **Embedding:** Hugging Face `all-MiniLM-L6-v2`
* **Vector Store:** ChromaDB
* **Framework:** Streamlit, LangChain-community
* **Deployment:** Streamlit Cloud

## 💬 開發過程與對話紀錄
在實作過程中，經歷了多項技術挑戰與解決方案：
* **環境衝突處理**：解決了 Windows 環境下 NumPy 的編譯錯誤，並透過虛擬環境 (venv) 隔離套件。
* **模型遷移**：因 `llama3-8b-8192` 退役，即時將系統遷移至 `llama-3.1
