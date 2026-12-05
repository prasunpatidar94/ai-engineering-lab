from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

# chatModel  = ChatAnthropic(model_name="claude-haiku-5-5" , max_tokens=100)
chatModel  = ChatAnthropic(model_name="claude-sonnet-5-5" , max_tokens=100, temperature=0)

result = chatModel.invoke(" give me 10 man names indian  ? ")

print(result.content)
# print(result)



