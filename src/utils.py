import streamlit as st

def display_chat_message(role, content):
    if role == "user":
        st.markdown(f"""
        <div style='background-color: #1e3a5f; padding: 12px; 
        border-radius: 10px; margin: 5px 0; color: #ffffff;'>
        👤 <b>You:</b> {content}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style='background-color: #1a3a2a; padding: 12px; 
        border-radius: 10px; margin: 5px 0; color: #ffffff;'>
        🤖 <b>Assistant:</b> {content}
        </div>
        """, unsafe_allow_html=True)

def display_source_documents(docs):
    with st.expander("📚 Source References"):
        for i, doc in enumerate(docs):
            st.markdown(f"**Reference {i+1}:**")
            st.info(doc.page_content[:300] + "...")
            st.divider()

def get_file_icon(file_type):
    icons = {
        "pdf": "📄",
        "image": "🖼️",
        "csv": "📊",
        "excel": "📊",
        "text": "📝"
    }
    return icons.get(file_type, "📁")

def format_file_size(size_bytes):
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes/1024:.1f} KB"
    else:
        return f"{size_bytes/(1024*1024):.1f} MB"