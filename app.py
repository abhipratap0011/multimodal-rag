import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from src.document_processor import process_uploaded_file
from src.rag_pipeline import split_text_into_chunks, create_vector_store, load_vector_store, answer_question
from src.utils import display_chat_message, display_source_documents, get_file_icon, format_file_size

# Page config
st.set_page_config(
    page_title="MultiModal RAG Assistant",
    page_icon="🧠",
    layout="wide"
)

# Header
st.title("🧠 MultiModal RAG Assistant")
st.markdown("**Ask questions about any PDF, Image, or CSV file using AI**")
st.divider()

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "processed_files" not in st.session_state:
    st.session_state.processed_files = []

# Sidebar
with st.sidebar:
    st.header("📁 Upload Documents")
    st.markdown("Supported: PDF, PNG, JPG, CSV, XLSX")
    
    uploaded_files = st.file_uploader(
        "Choose files",
        accept_multiple_files=True,
        type=['pdf', 'png', 'jpg', 'jpeg', 'csv', 'xlsx', 'xls']
    )
    
    if uploaded_files:
        if st.button("🚀 Process Documents", type="primary", use_container_width=True):
            all_text = ""
            
            with st.spinner("Processing documents..."):
                for uploaded_file in uploaded_files:
                    file_type = uploaded_file.name.split('.')[-1].lower()
                    icon = get_file_icon(file_type)
                    
                    st.write(f"{icon} Processing: {uploaded_file.name}")
                    
                    text, ftype = process_uploaded_file(uploaded_file)
                    all_text += f"\n\n=== Document: {uploaded_file.name} ===\n{text}"
                    
                    if uploaded_file.name not in st.session_state.processed_files:
                        st.session_state.processed_files.append(uploaded_file.name)
            
            with st.spinner("Creating knowledge base..."):
                chunks = split_text_into_chunks(all_text)
                st.session_state.vector_store = create_vector_store(chunks)
            
            st.success(f"✅ {len(uploaded_files)} document(s) processed!")
            st.info(f"📊 Created {len(chunks)} knowledge chunks")
    
    if st.session_state.processed_files:
        st.divider()
        st.subheader("📚 Processed Documents")
        for fname in st.session_state.processed_files:
            st.markdown(f"✅ {fname}")
    
    st.divider()
    if st.button("🗑️ Clear All", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.vector_store = None
        st.session_state.processed_files = []
        if os.path.exists("faiss_index"):
            import shutil
            shutil.rmtree("faiss_index")
        st.rerun()

# Main chat area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💬 Chat with your Documents")
    
    # Display chat history
    for message in st.session_state.chat_history:
        display_chat_message(message["role"], message["content"])
    
    # Question input
    question = st.chat_input("Ask anything about your documents...")
    
    if question:
        if st.session_state.vector_store is None:
            st.warning("⚠️ Please upload and process documents first!")
        else:
            # Add user message
            st.session_state.chat_history.append({
                "role": "user",
                "content": question
            })
            
            with st.spinner("🤔 Thinking..."):
                answer, source_docs = answer_question(
                    question, 
                    st.session_state.vector_store
                )
            
            # Add assistant message
            st.session_state.chat_history.append({
                "role": "assistant", 
                "content": answer
            })
            
            display_source_documents(source_docs)
            st.rerun()

with col2:
    st.subheader("📊 Stats")
    st.metric("Documents Processed", len(st.session_state.processed_files))
    st.metric("Questions Asked", len([m for m in st.session_state.chat_history if m["role"] == "user"]))
    
    if st.session_state.vector_store:
        st.success("🟢 Knowledge Base Active")
    else:
        st.error("🔴 No Documents Loaded")
    
    st.divider()
    st.subheader("💡 Sample Questions")
    st.markdown("""
    - *"Summarize this document"*
    - *"What are the key findings?"*
    - *"What does the data show?"*
    - *"Explain the main concepts"*
    - *"What are the conclusions?"*
    """)