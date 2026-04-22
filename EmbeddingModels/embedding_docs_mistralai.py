from langchain_mistralai import MistralAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = MistralAIEmbeddings(model='mistral-embed')

documents = [
    "Islamabad is the capital of Pakistan",
    "Jakarta is the capital of Indonesia",
    "Paris is the capital of France"
]

result = embedding.embed_documents(documents)

print(str(result))