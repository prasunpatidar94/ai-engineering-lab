
from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings

# Initialize embedding model
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# Initialize semantic chunker
splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=90,
    buffer_size=1,
    min_chunk_size=100
)

# Sample document
text = """
Java is a popular programming language.
Java supports object-oriented programming.
Java is widely used in enterprise applications.

Python is a popular programming language.
Python is widely used in machine learning.
Python provides many libraries for data science.

Machine learning is a subset of artificial intelligence.
Deep learning uses neural networks.
"""

# Generate semantic chunks
chunks = splitter.split_text(text)

# Display chunks
for i, chunk in enumerate(chunks, start=1):
    print(f"\n========== CHUNK {i} ==========")
    print(chunk)
