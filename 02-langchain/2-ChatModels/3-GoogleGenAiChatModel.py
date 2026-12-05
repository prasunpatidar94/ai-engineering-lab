from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

chat_model = ChatGoogleGenerativeAI(chat_model='<MODEL NAME >', temperature=0.0, max_completion_tokens=10)

result = chat_model.invoke("What is Book?")

print(result)