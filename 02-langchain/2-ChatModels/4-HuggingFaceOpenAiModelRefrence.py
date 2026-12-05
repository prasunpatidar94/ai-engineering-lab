# from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
# from dotenv import load_dotenv

# load_dotenv()

# select_llm = HuggingFaceEndpoint(repo_id='meta-llama/Llama-3.2-1B-Instruct',task='text-generation')

# chat_model = ChatHuggingFace(llm=select_llm,temperature=0.0, max_completion_tokens=10)

# result = chat_model.invoke("what is sun?")

# print(result)
from dotenv import load_dotenv
import os
from langchain_core.messages import HumanMessage
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

# 1. Set task to "conversational" so the provider accepts the chat model
select_llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.04",
    task="text-generation",
    huggingfacehub_api_token=token
)

# 2. Wrap it with ChatHuggingFace to handle chat message formatting
chat_model = ChatHuggingFace(llm = select_llm)


# 3. Invoke using chat messages
result = chat_model.invoke([HumanMessage(content="What is the sun?")])

print(result.content)