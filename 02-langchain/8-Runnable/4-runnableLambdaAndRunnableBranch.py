from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableLambda, RunnablePassthrough , RunnableBranch
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic( model_name="claude-haiku-5-5")

templateSummary = PromptTemplate(
    template='''Give me summary of {topic} .''',
    validate_template=True,
    input_variables= ['topic']
)


templateSummaryMore = PromptTemplate(
    template='''Give me summary of {text} .''',
    validate_template=True,
    input_variables= ['text']
)

parser = StrOutputParser()


# def countLength(input):
#     return len(input.split())<500


chain = RunnableSequence(  templateSummary , model , parser)

finalChain= chain | RunnableBranch(
    (lambda x:len(x.split())>200, templateSummaryMore| model | parser),
     RunnablePassthrough()
)

# finalChain.get_graph().print_ascii()

print(finalChain.invoke({"topic":"AI"}))