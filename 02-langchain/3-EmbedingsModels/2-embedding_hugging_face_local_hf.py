from langchain_huggingface import HuggingFaceEmbeddings
import os

os.environ['HF_HOME'] = 'C:/software/Hugging_face/'
embeddings = HuggingFaceEmbeddings(model_name ='sentence-transformers/all-MiniLM-L6-v2')

text = "this is india..!"
vector = embeddings.embed_query(text)

print(str(vector))

# decode = embeddings.d

