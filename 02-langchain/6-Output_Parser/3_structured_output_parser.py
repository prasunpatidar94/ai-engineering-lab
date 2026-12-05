from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers  import StructuredOutputParser, ResponseSchema

load_dotenv()

model = ChatAnthropic(
    model_name="claude-haiku-5-5"
)

schema = [
    ResponseSchema(name= 'fact-1' , description = 'Fect 1 about the topic'),
    ResponseSchema(name= 'fact-2' , description = 'Fect 2 about the topic'),
    ResponseSchema(name= 'fact-3' , description = 'Fect 3 about the topic')
]

parser = StructuredOutputParser.from_response_schemas(schema)

template  = PromptTemplate(
    template='''give me 3 fects about the {topic}. 
     
       {formate} ''',
    input_variables=["topic"],
    partial_variables={"formate": parser.get_format_instructions()}

)

chain = template | model | parser 

result= chain.invoke({"topic":"Mahakal Mandir"})

print(result)


