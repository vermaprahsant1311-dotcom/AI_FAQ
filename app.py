import streamlit as st

from services.helpers import load_css

st.set_page_config(
    page_title="AI FAQ System",
    page_icon="🤖",
    layout="wide",
)

load_css()

st.markdown(
    """
    <h1 class="main-title">🤖 AI Powered FAQ System</h1>
    <p class="sub-title">
    Upload PDFs • Build Knowledge Base • Chat with AI
    </p>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="card">
        <h3>📄 Upload PDFs</h3>
        <p>Create your AI knowledge base from PDF documents.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="card">
        <h3>💬 Ask Questions</h3>
        <p>Use Gemini to answer questions from your documents.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="card">
        <h3>📊 Analytics</h3>
        <p>Track uploaded documents and chatbot usage.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()

st.info("👈 Use the sidebar to upload a PDF and start chatting with your AI assistant.")