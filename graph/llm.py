
import os
from langchain_openai import ChatOpenAI
from config import MODEL_NAME

llm = ChatOpenAI(
    model=MODEL_NAME,
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0
)
