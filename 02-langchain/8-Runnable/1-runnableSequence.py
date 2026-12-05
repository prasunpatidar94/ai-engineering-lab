from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence 
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic( model_name="claude-haiku-5-5")

templateSummary = PromptTemplate(
    template='''Give me summary of {topic} in 200 words ...!''',
    validate_template=True,
    input_variables= ['topic']
)

templatePoints = PromptTemplate(
    template='''Give me 5 points on {summary} with point sequence.''',
    validate_template=True,
    input_variables= ['summary']
)

parser = StrOutputParser()

# first type of RunnableSequence chain code 
# chain = RunnableSequence(templateSummary, model, parser, templatePoints, model, parser)

# second type of expression chain code 
chain = templateSummary | model | parser | templatePoints | model | parser

result = chain.invoke({'topic':"disadvantage of AI"})

print(result)

