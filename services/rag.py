from langchain_core.prompts import ChatPromptTemplate

from services.embeddings import get_embeddings
from services.vector_db import load_vector_store
from services.llm import get_llm
from services.config import TOP_K


class RAGPipeline:

    def __init__(self):

        # Load Embeddings
        embeddings = get_embeddings()

        # Load Vector Database
        self.vector_store = load_vector_store(embeddings)

        # Create Retriever
        self.retriever = self.vector_store.as_retriever(
            search_kwargs={
                "k": TOP_K
            }
        )

        # Load LLM
        self.llm = get_llm()

        # Prompt Template
        self.prompt = ChatPromptTemplate.from_template(
            """
You are an AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply exactly:

"I couldn't find that information in the uploaded document."

-------------------------
Context:
{context}

-------------------------
Question:
{question}

Answer:
"""
        )

        # Create LCEL Chain (Prompt → LLM)
        self.chain = self.prompt | self.llm

    def ask(self, question):

    # Retrieve Relevant Documents
        docs = self.retriever.invoke(question)

    # Combine Context
        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        # Generate Response
        response = self.chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        content = response.content

        # Convert Gemini structured response to plain text
        if isinstance(content, list):

            text_parts = []

            for item in content:

                if isinstance(item, dict):

                    if item.get("type") == "text":

                        text_parts.append(
                            item.get("text", "")
                        )

            content = "\n".join(text_parts)

        return content, docs