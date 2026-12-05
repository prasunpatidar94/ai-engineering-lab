from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
#import the messages types :
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage


load_dotenv()

model = ChatAnthropic(
    model_name="claude-haiku-5-5",
    max_tokens = 100
)

messages = [
    SystemMessage("you are the helpful assistant"),
]

while True:
    user_input = input("Type Hear: ")
    if(user_input=='bye'):
        break
    messages.append(HumanMessage(user_input))
    ai_output = model.invoke(user_input)
    messages.append(ai_output)
    print(ai_output.content)

print(messages)




[SystemMessage(content='you are the helpful assistant', additional_kwargs={}, response_metadata={}), HumanMessage(content='hello', additional_kwargs={}, response_metadata={}),
  AIMessage(content='Hello! How can I help you today?', additional_kwargs={}, response_metadata={'id': 'msg_011Ch8wSgfYDNNzrJEvaL2yn', 'container': None, 'diagnostics': None, 'model': 'claude-sonnet-5-5', 'stop_details': None, 'stop_reason': 'end_turn', 'stop_sequence': None, 'usage': {'cache_creation': {'ephemeral_1h_input_tokens': 0, 'ephemeral_5m_input_tokens': 0}, 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': 0, 'inference_geo': 'global', 'input_tokens': 10, 'output_tokens': 13, 'output_tokens_details': {'thinking_tokens': 0}, 'server_tool_use': None, 'service_tier': 'standard', 'speed': 'standard'}, 'model_name': 'claude-sonnet-5-5', 'model_provider': 'anthropic'}, id='lc_run--01a1eaac-aad6-7552-a3db-25522090346b-0', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 10, 'output_tokens': 13, 'total_tokens': 23, 'input_token_details': {'cache_read': 0, 'cache_creation': 0, 'ephemeral_5m_input_tokens': 0, 'ephemeral_1h_input_tokens': 0}, 'output_token_details': {'reasoning': 0}}), 
  HumanMessage(content='which is bigger number 0 or 19', additional_kwargs={}, response_metadata={}), 
  AIMessage(content="**19** is bigger than 0.\n\nOn a number line, 19 is 19 units to the right of 0, so it's greater: 19 > 0.", additional_kwargs={}, response_metadata={'id': 'msg_011Ch8wUPYhmTpwGUPrjhkmk', 'container': None, 'diagnostics': None, 'model': 'claude-sonnet-5-5', 'stop_details': None, 'stop_reason': 'end_turn', 'stop_sequence': None, 'usage': {'cache_creation': {'ephemeral_1h_input_tokens': 0, 'ephemeral_5m_input_tokens': 0}, 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': 0, 'inference_geo': 'global', 'input_tokens': 20, 'output_tokens': 47, 'output_tokens_details': {'thinking_tokens': 0}, 'server_tool_use': None, 'service_tier': 'standard', 'speed': 'standard'}, 'model_name': 'claude-sonnet-5-5', 'model_provider': 'anthropic'}, id='lc_run--01a1eaad-056a-76f7-be0d-73c8ad029d90-0', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 20, 'output_tokens': 47, 'total_tokens': 67, 'input_token_details': {'cache_read': 0, 'cache_creation': 0, 'ephemeral_5m_input_tokens': 0, 'ephemeral_1h_input_tokens': 0}, 'output_token_details': {'reasoning': 0}}), 
  HumanMessage(content='then add 10 in bigger number ', additional_kwargs={}, response_metadata={}), 
]