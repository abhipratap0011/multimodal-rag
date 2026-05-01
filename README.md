# 🧠 MultiModal RAG Assistant

> Chat with any PDF, Image, or CSV file using AI — powered by Groq LLM + FAISS

[![Live Demo](https://img.shields.io/badge/🤗%20Hugging%20Face-Live%20Demo-blue)](https://huggingface.co/spaces/Abhi001999/multimodal-rag)
[![GitHub](https://img.shields.io/badge/GitHub-Repository-black)](https://github.com/abhipratap0011/multimodal-rag)
[![Python](https://img.shields.io/badge/Python-3.10-green)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red)](https://streamlit.io)

## 🔴 Live Demo
**Try it now:** [huggingface.co/spaces/Abhi001999/multimodal-rag](https://huggingface.co/spaces/Abhi001999/multimodal-rag)

---

## 🚀 What It Does
MultiModal RAG Assistant lets you upload any document and have an intelligent conversation with it using AI. No more manually searching through long PDFs or CSVs — just ask questions in plain English.

### Supported File Types
- 📄 **PDF** — Research papers, reports, CVs, contracts
- 🖼️ **Images** — Charts, diagrams, screenshots, photos
- 📊 **CSV/Excel** — Datasets, financial data, analytics

---

## ✨ Features
- **Multimodal ingestion** — Handles text, images and tabular data in one pipeline
- **RAG architecture** — Retrieval-Augmented Generation for accurate answers
- **Source citations** — Shows exactly which part of the document the answer came from
- **Real-time chat** — Conversational interface with full chat history
- **Multi-document support** — Upload and query multiple files simultaneously
- **Fast inference** — Powered by Groq's ultra-fast LLaMA 3 inference

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | Groq LLaMA 3.1 8B |
| Embeddings | HuggingFace sentence-transformers |
| Vector Store | FAISS |
| RAG Framework | LangChain |
| PDF Processing | PyPDF2 |

---

## 📦 Installation

```bash
