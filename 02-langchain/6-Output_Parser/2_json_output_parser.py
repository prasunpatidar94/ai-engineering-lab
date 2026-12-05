from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatAnthropic(
   model_name="claude-haiku-5-5"
)

# thius is good to get the data form llm in json fomate but hear is one problem we hac not inforce the any json structured so llm given same statuctore the data in json 
# limitaion : can not inforce the shema of the jason ... outpput will very besed oin the inpur quersy and may be soie of the extra or mixx the verivale 
parser = JsonOutputParser()
template = PromptTemplate(
    template='give me location, city, pincode and  mandir name of {place} \n {formate}',
    input_variables=['place'],
    partial_variables={"formate": parser.get_format_instructions() }
)

# prompt = template.format(place='Mahakal Mandir')

# result = model.invoke(prompt)

# print(result)


chain = template | model | parser 

result = chain.invoke({'place':'Mahakal Mandir'})

print(result)

# res1= parser.parse(result.content)
# print(res1)

