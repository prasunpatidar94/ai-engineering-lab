from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic( model_name="claude-haiku-5-5")

templateSummary = PromptTemplate(
    template= '''give me 5 line summary of given {text}
''',
validate_template= True,
input_variables= ["text"],
)

parser = StrOutputParser()

# this loader is help us to lod the text type if data form txt files  
# and it will load one file as one item of list  
# that means 1 file one list in item 2 file 2 list in iteams .
loader= TextLoader('9-DocumentLoader/input/testLoaderInput.txt', encoding='utf-8')

text =  loader.load()

chain  = templateSummary | model | parser

print(type(text) ,'and ' , type(text[0]))

print(chain.invoke({'text':text[0].page_content}))

