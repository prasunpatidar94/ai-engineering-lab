from langchain_huggingface import ChatHuggingFace ,HuggingFacePipeline
import streamlit as st
import os

os.environ['HF_HOME'] = 'C:/software/Hugging_face/'

llm =  HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation',
    device=0, 
    pipeline_kwargs=dict(
        max_new_tokens=1000
    )
)
model = ChatHuggingFace(llm=llm)

st.header("Local Search Tool")
input = st.text_input('Write Hear...')

if st.button("Submit"):
    st.write( model.invoke(input).content)
