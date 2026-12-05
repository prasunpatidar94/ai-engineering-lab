from langchain_anthropic  import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic( model_name="claude-haiku-5-5")

template = PromptTemplate(
    template='give me 5 points for {topic}',
    validate_template=True,
    input_variables=["topic"]
    
)
parser = StrOutputParser()

chains = template | model | parser

result = chains.invoke({"topic":"Mahakal Nagari"})

chains.get_graph().print_ascii()
print(result)
