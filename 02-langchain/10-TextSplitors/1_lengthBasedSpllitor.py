from langchain_text_splitters import CharacterTextSplitter


text_input = """
Artificial Intelligence (AI) is one 
of the most transformative technologies in the modern world. It enables machines and computer systems to perform tasks that
 typically require human intelligence, such as learning, problem-solving, decision-making, understanding language,
   and recognizing patterns. AI is widely used in industries such as healthcare, finance, education, banking, manufacturing,
     and software development. Technologies like Machine Learning, Deep Learning, Natural Language Processing, Generative
       AI, and Large Language Models (LLMs) are driving innovation. AI-powered tools such as ChatGPT help developers write
         code, debug applications, generate documentation, analyze data, and improve productivity. Retrieval-Augmented
           Generation (RAG) allows AI systems to provide more accurate responses using external knowledge sources.
             AI agents can independently perform tasks, interact with tools, and automate complex workflows.
               As AI continues to evolve, learning AI technologies and developing practical skills will be essential 
               for future career growth and digital transformation.Artificial Intelligence (AI) 
               is one of the most transformative technologies in the modern world. It enables machines and computer 
               systems to perform tasks that typically require human intelligence, such as learning, problem-solving,
                 decision-making, understanding language, and recognizing patterns. AI is widely used 
                 in industries such as healthcare, finance, education, banking, manufacturing, and software development.
                   Technologies like Machine Learning, Deep Learning, Natural Language Processing, Generative AI, and Large 
                   Language Models (LLMs) are driving innovation. AI-powered tools such as ChatGPT help developers write code, debug
                     applications, generate documentation, analyze data, and improve productivity. Retrieval-Augmented Generation (RAG) 
                     allows AI systems to provide more accurate responses using external knowledge sources.
                       AI agents can independently perform tasks, interact with tools, and automate complex workflows. As AI continues
                         to evolve, learning AI technologies and
                     developing practical skills will be essential for future career growth and digital transformation.
"""
splitter =CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap =5,
    separator =""
)

seprated_text = splitter.split_text(text_input)

print(len(seprated_text))
print(seprated_text)