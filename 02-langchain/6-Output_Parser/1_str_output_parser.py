from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers  import StrOutputParser

load_dotenv()

model = ChatAnthropic(
    model_name="claude-haiku-5-5"
)



# Prompst 1
template1 = PromptTemplate(
    template= "Write the detailed report on {topic}",
    input_variables=['topic']

)

# Prompt 2
template2 = PromptTemplate(
    template= "Write a 5 line summay on given text. /n  {text}",
    input_variables=['text']

)

# Good approch to us ethe chain  instence or manual caller

# StrOutputParser is the best  option ehrn you  need  string parsert like chat bot etc but return type String 
parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser

result = chain.invoke({'topic':'Mahakal Mandir'})

print(result)


# first approch the to call the all things in python 

# # call first
# prompt1 = template1.invoke({"topic":"Mahakal Mandir"})
# result1= model.invoke(prompt1)

# # Call second

# prompt2 = template2.invoke({"text": result1})
# result2= model.invoke(prompt2)

# print (result2.content)

