from langchain_text_splitters import RecursiveCharacterTextSplitter




text_input = """
Artificial Intelligence (AI)
Introduction

Artificial Intelligence (AI) is one of the most transformative technologies in the modern world. It enables machines and computer systems to perform tasks that typically require human intelligence, such as learning, problem-solving, decision-making, understanding languages, and recognizing patterns.

Key Technologies in AI
- Machine Learning (ML): Enables systems to learn from data and improve performance.
- Deep Learning (DL): Uses neural networks to solve complex problems.
- Natural Language Processing (NLP): Helps machines understand and process human language.
- Generative AI: Generates text, images, code, and other content.
- Large Language Models (LLMs): Understand and generate human-like responses.
- Retrieval-Augmented Generation (RAG): Improves AI responses by using external knowledge sources.
Applications of AI

AI is widely used in healthcare, finance, banking, education, manufacturing, and software development. AI-powered tools like ChatGPT help developers write code, debug applications, generate documentation, analyze data, and improve productivity.

Future of AI

AI agents can independently perform tasks, interact with tools, and automate complex workflows. As AI continues to evolve, learning AI technologies and developing practical skills will be essential for career growth, innovation, and digital transformation.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap =5
)



outText = splitter.split_text(text_input)

print(len(outText))
print(outText)