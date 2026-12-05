from  langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='gpt-3.5-tyyras')

result = llm.invoke("what is the AI ? Note: explain is 3 line of 30 words!")

print(result) 

# as we know now we have chat models istence 