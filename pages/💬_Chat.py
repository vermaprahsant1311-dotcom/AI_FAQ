import streamlit as st

from services.helpers import load_css
from services.rag import RAGPipeline

import json
import os
import time
from datetime import datetime

# ---------------------------------------
# Page Configuration
# ---------------------------------------

st.set_page_config(
    page_title="AI Chat",
    page_icon="💬",
    layout="wide"
)

load_css()

st.markdown("""
<h1 class='main-title'>💬 AI Assistant</h1>
<p class='sub-title'>
Ask questions about your uploaded PDF.
</p>
""", unsafe_allow_html=True)

st.divider()

# ---------------------------------------
# Analytics File
# ---------------------------------------

LOG_FILE = "analytics/chat_logs.json"

os.makedirs("analytics", exist_ok=True)

# ---------------------------------------
# Load RAG Pipeline
# ---------------------------------------

try:
    rag = RAGPipeline()

except Exception as e:

    st.warning("⚠ Please upload a PDF and build the Knowledge Base first.")

    st.code(str(e))

    st.stop()

# ---------------------------------------
# Session State
# ---------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------------
# Display Previous Messages
# ---------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------------------
# Chat Input
# ---------------------------------------

question = st.chat_input("Ask anything about your document...")

if question:

    # ---------------- User Message ----------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    # ---------------- AI Message ----------------

    with st.chat_message("assistant"):

        with st.spinner("🤖 Thinking..."):

            st.write("Step 1: Calling RAG...")

            start = time.time()

            answer, docs = rag.ask(question)

            st.write("Step 2: RAG Finished")

            end = time.time()

            st.write("Step 3: Response received")

            response_time = round(end - start, 2)

            st.markdown(answer)

            if docs:

                with st.expander("📚 Sources"):

                    for i, doc in enumerate(docs, start=1):

                        page = doc.metadata.get("page", 0)

                        st.markdown(
                            f"### 📄 Source {i} (Page {page+1})"
                        )

                        st.write(
                            doc.page_content[:500]
                        )

                        st.divider()

    # ---------------------------------------
    # Save Analytics
    # ---------------------------------------

    log = {

        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "question": question,

        "answer": answer,

        "response_time": response_time,

        "retrieved_chunks": len(docs)

    }

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, "r") as f:

            try:
                data = json.load(f)

            except:

                data = []

    else:

        data = []

    data.append(log)

    with open(LOG_FILE, "w") as f:

        json.dump(data, f, indent=4)

    # ---------------- Save Assistant Message ----------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# ---------------------------------------
# Sidebar
# ---------------------------------------

with st.sidebar:

    st.header("⚙️ Chat Controls")

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()