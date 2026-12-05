from langchain_anthropic import ChatAnthropic
from langchain_core.prompts  import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import Field, BaseModel
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(
    model_name= 'claude-haiku-5-5'
)

class Details(BaseModel):
    placeName:str = Field(description="Name of the place")
    pincode : int = Field(description="pincode of  the place")
    city: str = Field(description="city of the place")
    
parser = PydanticOutputParser(pydantic_object=Details)

template = PromptTemplate(
    template=''' give me the details about the {place}
    
    {formate}''',
    input_variables=['place'],
    partial_variables={"formate":parser.get_format_instructions()}
)

chain = template | model | parser

result = chain.invoke({'place': 'Mahakal Mandir'})

print(result.placeName)