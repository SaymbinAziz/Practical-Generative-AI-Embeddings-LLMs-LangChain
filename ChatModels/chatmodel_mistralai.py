from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

model = ChatMistralAI(model='mistral-small-2506')

result = model.invoke("Write a 5 line poem on cricket")

print(result.content)