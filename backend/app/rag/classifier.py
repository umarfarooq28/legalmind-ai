from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

def classify_general_or_unanswerable(question: str) -> str:
    llm = ChatGroq(
        api_key=os.getenv("groq_api_key"),
        model=os.getenv("groq_model_id"),
        temperature=0
    )
    prompt = f"""Classify this question as either GENERAL or UNANSWERABLE.
GENERAL = answerable from general legal knowledge
UNANSWERABLE = too vague, personal, or outside legal domain

Question: {question}
Reply with one word only: GENERAL or UNANSWERABLE"""

    return llm.invoke(prompt).content.strip()