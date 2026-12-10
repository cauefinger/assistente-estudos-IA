import os
import sys

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    sys.exit(
        "GROQ_API_KEY não encontrada. Copie o arquivo .env.example para .env "
        "e coloque a sua chave (crie uma grátis em https://console.groq.com/keys)."
    )

llm = ChatGroq(model="openai/gpt-oss-120b")
