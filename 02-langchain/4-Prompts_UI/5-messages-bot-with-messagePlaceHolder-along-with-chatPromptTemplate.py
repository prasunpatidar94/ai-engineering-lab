from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate ,MessagesPlaceholder
from dotenv import load_dotenv
load_dotenv()

#Chat Tewmplate:
chat_template = ChatPromptTemplate([
    ('system',''),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{user_query}')
]) 

# Load History
chat_history = []

with open('4-Prompts_UI/chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)
#Create Prompts

prompt = chat_template.invoke(
    {'chat_history':chat_history, 'user_query':'what is status ..?'}
)
print(prompt)
