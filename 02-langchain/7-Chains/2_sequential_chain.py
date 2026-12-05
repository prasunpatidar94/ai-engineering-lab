from langchain_anthropic import ChatAnthropic
from  langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model_name="claude-haiku-5-5")
parser = StrOutputParser()
templateReport = PromptTemplate(
    template= 'give me detailed report fo the given {topic}',
    validate_template=True,
    input_variables= ['topic']
)
templateSummary = PromptTemplate(
    template= 'give me summary of given report {report}',
    validate_template=True,
    input_variables= ['report']
)

chains = templateReport | model | parser | templateSummary | model | parser

print(templateReport)
print(templateSummary)

chains.get_graph().print_ascii()
result = chains.invoke({"topic":"Mahakal Mandir"})


print(result)