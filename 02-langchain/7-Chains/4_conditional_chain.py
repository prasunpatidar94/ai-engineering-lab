from langchain_anthropic  import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables  import RunnableBranch, RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field
from typing import Literal

load_dotenv()

user_feedback= '''
  i got the bad product and i am avery sad to bought this ...
'''

model  =  ChatAnthropic(model_name= 'claude-haiku-5-5')

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="this is for sentiment of any feedback")

parser = PydanticOutputParser(pydantic_object=Feedback)
parserStr= StrOutputParser()


templateFeedback= PromptTemplate(
    template= ''' we have one feedback  from customer in that i want to get the sentiment  based on the feedback 
     feedback is :
      {feedback} 
      .
      
      {formate}''',
    validate_template=True,
    input_variables=["feedback"],
    partial_variables={"formate": parser.get_format_instructions() }

)

templateForPositive= PromptTemplate(
    template=''' write the good reply for the Positive sentiment feedback...
     FEEDBACK:  {feedback}''',
     validate_template= True,
     input_variables=["feedback"]

)
templateForNegative= PromptTemplate(
    template=''' write the good reply for the Negative sentiment feedback...
     FEEDBACK:  {feedback}''',
     validate_template= True,
     input_variables=["feedback"]

)

# mainChain = templateFeedback | model | parser

chain = RunnableBranch(
    (lambda x:x.sentiment=='positive',templateForPositive | model | parserStr),
    (lambda x:x.sentiment=='negative',templateForNegative | model | parserStr),
    RunnableLambda(lambda x:"No sentiment found ...!")

)

mainChain =   templateFeedback | model | parser | chain

mainChain.get_graph().print_ascii()

result = mainChain.invoke({'feedback':user_feedback})

print(result)