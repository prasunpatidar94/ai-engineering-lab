
from langchain_anthropic   import ChatAnthropic
from config import ANTHROPIC_MODEL, validate_config


def initialize_llm():
    validate_config()
    llm = ChatAnthropic(
        model_name= ANTHROPIC_MODEL
    )
    return llm

