from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import os

# load_dotenv()
os.environ['HF_HOME'] = 'C:/software/Hugging_face/'
embeddings = HuggingFaceEmbeddings(model_name ='sentence-transformers/all-MiniLM-L6-v2')
docu = [
    "The Mahakaleshwar Temple is located in Ujjain, Madhya Pradesh, India.",
    "It is one of the twelve sacred Jyotirlingas of Lord Shiva.",
    "The temple is famous for its divine Bhasma Aarti, performed early in the morning.",
    "Millions of devotees visit the temple every year to seek Lord Shiva's blessings.",
    "The temple is a symbol of faith, devotion, peace, and spiritual energy."
]

query = "tell  me about the Mahakaleshwar ? "
docEmbed = embeddings.embed_documents(docu)
queryEmbed =  embeddings.embed_query(query)

score = cosine_similarity([queryEmbed],docEmbed )[0]

print(score)

list_score = list(enumerate(score))
print(list_score)

sorted_list_score = sorted(list_score, key= lambda a:a[1])[-1]

print(sorted_list_score)

index , value_score = sorted_list_score

print(docu)
print("-------------------------------------------------------------")
print(query)
print("-------------------------------------------------------------")
print(docu[index])