from langchain_anthropic import ChatAnthropic 
from dotenv import load_dotenv

load_dotenv()


# os.environ['HF_HOME'] = 'C:/software/Hugging_face/'

# run local model  we need to prepare pipline 
# llm = HuggingFacePipeline.from_model_id(
#     model_id= 'TinyLlama/TinyLlama-1.1B-Chat-v1.0',
#     task = 'text-generation',
#     device = 0
# )

# load the pipeline in model
# model= chatHuggingface (llm=llm)
model = ChatAnthropic(model_name="claude-sonnet-5-5" , max_tokens=200)

chat_history =[]

while True:
    print("=======================================")
    user_input = input("you: ")
    chat_history.append(user_input)
    if user_input == "bye":
        break
    result = model.invoke(chat_history)
    chat_history.append(result.content)
    print('AI ',result.content)
    print("=======================================")

print('chat_history: ' ,chat_history) 