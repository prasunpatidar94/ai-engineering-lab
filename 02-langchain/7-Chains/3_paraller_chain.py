from langchain_anthropic  import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables  import RunnableParallel

load_dotenv()

inputContent = """
React JS – Modern Frontend UI Technology

1. Introduction to React JS

React JS is an open-source JavaScript library developed by Meta for building modern, interactive, and reusable user interfaces. It is primarily used for developing single-page applications (SPAs), dashboards, enterprise applications, e-commerce platforms, and dynamic web applications.

React follows a component-based architecture, which means the user interface is divided into smaller, independent, and reusable components. Each component manages a specific part of the application interface. For example, a banking application can have separate components for the navigation bar, account summary, transaction history, payment form, and user profile.

React uses a declarative programming approach. Developers describe how the UI should look based on application state, and React efficiently updates the interface whenever the state changes.

2. Component-Based Architecture

Components are the fundamental building blocks of React applications. A component is generally a JavaScript function that returns JSX.

React supports functional components and hooks for managing state, lifecycle-related behavior, and reusable logic.

Developers who understand React fundamentals, modern hooks, Redux Toolkit, API integration, performance optimization, testing, and UI architecture can build professional frontend applications and integrate them effectively with backend technologies such as Java Spring Boot and microservices.
"""

model = ChatAnthropic(model_name="claude-haiku-5-5")


parser = StrOutputParser()

templateNotes = PromptTemplate(
    template='create relavent notes for given content {text}',
    validate_template= True,
    input_variables=["text"] 
)

templateQuizes = PromptTemplate(
    template=' give me relavent Quizes for given content {text}',
    validate_template= True,
    input_variables=["text"] 
)

templateMerge = PromptTemplate(
    template=''' merge the both content 
    NOTES: {notes}  
    QUIZZES :{quizes}''',
    validate_template= True,
    input_variables=["notes" , "quizes"] 
)



# templateMerge = PromptTemplate(
#     template='''Merge both contents:

#     NOTES:
#     {notes}

#     QUIZZES:
#     {quizes}
#     ''',
#     validate_template=True,
#     input_variables=["notes", "quizes"]
# )



chainNotesAndQuizes= RunnableParallel(
    notes = templateNotes | model | parser,
    quizes = templateQuizes | model | parser
)

chainMerge = chainNotesAndQuizes | templateMerge | model | parser

chainMerge.get_graph().print_ascii()

result = chainMerge.invoke({"text": inputContent})

print (result)
