from langchain_huggingface import ChatHuggingFace
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
model = ChatHuggingFace(model_name= 'claude-haiku-5-5' )

st.header("Research Tool")

user_input = st.text_input("Give me prompt")
if st.button("Submit"):
    print(user_input)
    output = model.invoke(user_input)
    print(output)

    answer = "\n".join(
    item["text"]
    for item in output.content
    if item.get("type") == "text"
)
    st.write(answer)
