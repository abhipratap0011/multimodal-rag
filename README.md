# 🧠 MultiModal RAG Assistant

> Chat with any PDF, Image, or CSV file using AI — powered by Groq LLM + FAISS

## 🚀 What It Does

MultiModal RAG Assistant lets you upload any document and have an intelligent conversation with it using AI. No more manually searching through long PDFs or CSVs — just ask questions in plain English.

### Supported File Types
- 📄 **PDF** — Research papers, reports, CVs, contracts
- 🖼️ **Images** — Charts, diagrams, screenshots, photos
- 📊 **CSV/Excel** — Datasets, financial data, analytics

## ✨ Features

- Multimodal ingestion — Handles text, images and tabular data in one pipeline
- RAG architecture — Retrieval-Augmented Generation for accurate answers
- Source citations — Shows exactly which part of the document the answer came from
- Real-time chat — Conversational interface with full chat history
- Multi-document support — Upload and query multiple files simultaneously
- Fast inference — Powered by Groq's ultra-fast LLaMA 3 inference

## 🛠️ Tech Stack

- Frontend: Streamlit
- LLM: Groq LLaMA 3.1 8B
- Embeddings: HuggingFace sentence-transformers
- Vector Store: FAISS
- RAG Framework: LangChain
- PDF Processing: PyPDF2

## 📦 Installation

Clone the repository and install dependencies:

git clone https://github.com/abhipratap0011/multimodal-rag.git
cd multimodal-rag
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

Add your GROQ_API_KEY to .env file and run:

streamlit run app.py

Get your free Groq API key at console.groq.com

## 🧠 How It Works

1. User uploads PDF, image, or CSV
2. Content extracted and split into chunks
3. Chunks converted to vectors using HuggingFace embeddings
4. Embeddings stored in FAISS index
5. User question matched to relevant chunks
6. Groq LLaMA 3 generates answer from retrieved context

## 👨‍💻 Author

**Abhishek Pratap Singh**
- M.Tech in AI from IIT Delhi
- Published Researcher at HICSS 2026
- AI Engineer at M3M India
- LinkedIn: linkedin.com/in/abhishek-pratap-singh-7927bb244

---
⭐ Star this repo if you found it useful!
