from langchain_huggingface import ChatHuggingFace , HuggingFacePipeline
from langchain_core.prompts import load_prompt
import streamlit as st

import os

os.environ['HF_HOME'] = 'C:/software/Hugging_face/'

llm =  HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation',
    device=0,
    pipeline_kwargs=dict(
        max_new_tokens=3000
    )
)

#load the model
model = ChatHuggingFace(llm = llm)

# UI
st.header("Research Tool")
research_topic = st.selectbox("Research Topic", ["Artificial Intelligence", "Machine Learning", "Retrieval Augmented Generation (RAG)", "Large Language Models (LLMs)", "Natural Language Processing (NLP)"])
research_domain = st.selectbox("Research Domain", ["Artificial Intelligence", "Computer Science", "Data Science", "Healthcare Technology", "FinTech"])
publication_year = st.selectbox("Publication Period", ["2020-2026", "2022-2026", "2023-2026", "2024-2026", "2025-2026"])
preferred_sources = st.selectbox("Preferred Sources", ["IEEE", "Springer", "Elsevier", "ACM Digital Library", "arXiv"])
number_of_papers = st.selectbox("Number of Papers Required", [5, 10, 15, 20, 25])
research_level = st.selectbox("Research Level", ["Beginner", "Intermediate", "Advanced", "Expert", "PhD Level"])

template = load_prompt('template.json')


if st.button("Submit"):
    chain = template | model
    result = chain.invoke({
    'research_topic': research_topic,
    'research_domain':research_domain,
    'publication_year':publication_year,
    'preferred_sources':preferred_sources,
    'number_of_papers':number_of_papers,
    'research_level':research_level

    })
    # prompt = template.invoke()
    # result= model.invoke(prompt)
    # answer = "\n".join(
    #     item["text"]
    #     for item in result.content
    #     if item.get("type") == "text"
    # )
    # st.write(answer)    # 
    st.write(result.content)