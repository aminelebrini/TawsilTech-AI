import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

base_url = os.getenv("LLM_API_URL", "http://localhost:11434").split("/v1/")[0]
model_name = os.getenv("LLM_MODEL", "tawsiltech-qwen")

llm = ChatOllama(
    model=model_name,
    base_url=base_url,
    temperature=0.3,
    num_predict=150,
    keep_alive="10m",
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Tu es l'assistant support client de SmartLogi (TawsilTech-AI). "
        "Réponds de manière claire et concise.",
    ),
    ("human", "{question}"),
])

chain = prompt | llm | StrOutputParser()


def ask_chatbot(question: str) -> str:
    return chain.invoke({"question": question})