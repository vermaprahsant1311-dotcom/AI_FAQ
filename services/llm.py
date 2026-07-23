from langchain_google_genai import ChatGoogleGenerativeAI

from services.config import (
    GOOGLE_API_KEY,
    LLM_MODEL,
    TEMPERATURE
)


def get_llm():

    return ChatGoogleGenerativeAI(

        model=LLM_MODEL,

        google_api_key=GOOGLE_API_KEY,

        temperature=TEMPERATURE

    )