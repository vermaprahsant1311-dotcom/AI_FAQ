import streamlit as st
import os

from services.helpers import load_css
from services.loader import load_pdf
from services.splitter import split_documents
from services.embeddings import get_embeddings
from services.vector_db import create_vector_store

# -----------------------
# Page Config
# -----------------------

st.set_page_config(
    page_title="Upload PDF",
    page_icon="📄",
    layout="wide"
)

load_css()

# -----------------------
# Title
# -----------------------

st.markdown("""
<h1 class='main-title'>📄 Upload Your Documents</h1>
<p class='sub-title'>
Create your AI Knowledge Base in seconds.
</p>
""", unsafe_allow_html=True)

st.divider()

# -----------------------
# Layout
# -----------------------

left, right = st.columns([2, 1])

# ============================
# LEFT COLUMN
# ============================

with left:

    st.markdown("""
    <div class="card">
    <h3>📂 Select PDF</h3>
    <p>Upload one PDF to build your AI Knowledge Base.</p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "",
        type=["pdf"],
        label_visibility="collapsed"
    )

    if uploaded_file:

        os.makedirs("data", exist_ok=True)

        save_path = os.path.join(
            "data",
            uploaded_file.name
        )

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("✅ PDF uploaded successfully!")

        if st.button("🚀 Build Knowledge Base"):

            with st.spinner("Reading PDF..."):

                documents = load_pdf(save_path)

                st.write("Number of pages:", len(documents))

            if documents:
                st.write(
                    "Extracted text preview:",
                    documents[0].page_content[:500]
                )

            with st.spinner("Splitting document..."):

                chunks = split_documents(documents)

                st.write("Number of chunks:", len(chunks))

            if chunks:
                st.write(
                    "Chunk preview:",
                    chunks[0].page_content[:300]
                )

            with st.spinner("Creating embeddings..."):

                embeddings = get_embeddings()

            with st.spinner("Building Vector Database..."):

                create_vector_store(
                    chunks,
                    embeddings
                )
            import json
            from datetime import datetime

            os.makedirs("metadata", exist_ok=True)

            metadata = {
                "pdf_name": uploaded_file.name,
                "pages": len(documents),
                "chunks": len(chunks),
                "chunk_size": 1000,
                "chunk_overlap": 200,
                "embedding_model": "models/gemini-embedding-001",
                "llm_model": "gemini-2.5-flash",
                "vector_db": "FAISS",
                "created_at": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            }

            with open("metadata/kb_info.json", "w") as f:
                json.dump(metadata, f, indent=4)

            st.success("🎉 Knowledge Base Created Successfully!")

# ============================
# RIGHT COLUMN
# ============================

with right:

    st.markdown("""
    <div class="card">
    <h3>📊 Information</h3>

    ✔ Supported Format<br><br>

    • PDF Files<br>
    • AI Search<br>
    • Fast Retrieval<br>
    • Gemini Powered

    </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    st.info("""
💡 Tips

• Use clean PDFs

• Avoid scanned images

• Smaller PDFs build faster

• Ask specific questions
""")

