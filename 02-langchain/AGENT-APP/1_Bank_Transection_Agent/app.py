from llm import initialize_llm
from config import validate_config
from langchain.agents import create_agent
from tool import transection_tools
from prompt import SYSTEM_PROMPT

# validation llm config 
validate_config()

# llm :
llm = initialize_llm()

# Create Agent in langchain
agent = create_agent(
    model= llm,
    tools= transection_tools,
    system_prompt= SYSTEM_PROMPT,
)

# mantain the hystory of the communication 
messages = []
print("\n======================================")
print(" FINTECH TRANSACTION SUPPORT AGENT")
print("======================================")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("Customer: ")

    if(user_input == "exit"):
        print("Agent: Thank you for contacting support.")
        break
    messages.append({
        "role":"user",
        "content": user_input
    })

    try:

        response = agent.invoke({
            "messages":messages
        })

        messages = response["messages"]
        # Display tool calls for learning/debugging
        for message in messages:
            for tool_call in getattr(message, "tool_calls", []):
                print(
                    f"\n[Agent selected tool: {tool_call['name']}]"
                )

        # Display final response
        final_message = messages[-1]

        print(f"\nAgent: {final_message.content}\n")
    except Exception as error:
        print(f"\nError: {error}\n")

