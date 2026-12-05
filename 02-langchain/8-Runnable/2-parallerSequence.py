from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic( model_name="claude-haiku-5-5")

templateSummary = PromptTemplate(
    template='''Give me summary of {topic} in 15 lines  ...!''',
    validate_template=True,
    input_variables= ['topic']
)

templatePoints = PromptTemplate(
    template='''Give me 5 points on {topic} with point sequence.''',
    validate_template=True,
    input_variables= ['topic']
)

parser = StrOutputParser()

chain = RunnableParallel({
    'Summary' : RunnableSequence(templateSummary, model, parser),
    'Points' : RunnableSequence(templatePoints, model, parser)
})

result = chain.invoke({'topic':'Advantage of AI..!'})

print (result['Summary'])
print('---')
print (result['Points'])
# {'Summary': 'Here is a summary of the advantages of AI in 15 lines:\n\n1. AI performs repetitive tasks quickly and without fatigue.\n2. It increases productivity and efficiency across many industries.\n3. AI reduces human error in calculations, analysis, and processes.\n4. It works around the clock, 24 hours a day, 7 days a week.\n5. AI helps in faster and more accurate medical diagnosis.\n6. It supports drug discovery and speeds up medical research.\n7. AI improves customer service through chatbots and virtual assistants.\n8. It enables personalized recommendations in shopping, entertainment, and learning.\n9. AI strengthens security by detecting fraud and cyber threats.\n10. It helps in analyzing huge amounts of data within seconds.\n11. AI supports education through adaptive learning and tutoring tools.\n12. It assists in dangerous jobs, reducing risks to human life.\n13. AI powers smart transportation, including self-driving vehicles and traffic management.\n14. It helps in scientific research, climate modeling, and disaster prediction.\n15. AI encourages innovation and creates new opportunities for growth and development.', 'Points': 'Here are 5 advantages of AI:\n\n1. **Increased Efficiency and Productivity:** AI can automate repetitive and time-consuming tasks, such as data entry, scheduling, and document processing, allowing people and businesses to get more work done in less time.\n\n2. **Improved Accuracy and Decision-Making:** AI systems can analyze large volumes of data quickly and identify patterns that humans might miss, leading to more accurate predictions and better-informed decisions.\n\n3. **24/7 Availability:** Unlike humans, AI systems do not need rest. They can operate continuously, providing round-the-clock services such as customer support chatbots and real-time monitoring.\n\n4. **Enhanced Healthcare and Medical Advancements:** AI helps in early disease detection, medical imaging analysis, drug discovery, and personalized treatment plans, which can lead to better patient outcomes and faster research.\n\n5. **Cost Reduction:** By automating processes and optimizing resource use, AI can lower operational costs for businesses over time, making services more affordable and accessible.'}


