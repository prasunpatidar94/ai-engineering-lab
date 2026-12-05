from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic( model_name="claude-haiku-5-5")

templateSummary = PromptTemplate(
    template= '''give me 5 questions \ Answeres of given {text}
''',
validate_template= True,
input_variables= ["text"],
)

parser = StrOutputParser()

loaderTextFromPdf = PyPDFLoader(file_path='9-DocumentLoader/pdf-books/LLM24aug.pdf').load()

print(loaderTextFromPdf[14].page_content)
print(loaderTextFromPdf[14].metadata)


chain  = templateSummary | model | parser

print(chain.invoke({"text":loaderTextFromPdf[14].page_content}))

