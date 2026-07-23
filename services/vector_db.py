from langchain_community.vectorstores import FAISS

from services.config import VECTOR_DB_PATH


def create_vector_store(chunks, embeddings):

    if not chunks:
        raise ValueError("No chunks generated from PDF")

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vector_store.save_local(VECTOR_DB_PATH)

    return vector_store


def load_vector_store(embeddings):

    return FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )