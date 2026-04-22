from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv


load_dotenv()

llm = ChatMistralAI(model='mistral-small-2506')

result = llm.invoke("What is the capital of Pakistan")

# print(result)
print(result.content)