import streamlit as st
from openai import OpenAI 

st.title("ChatGpt-Like Clone")

client = OpenAI(api_key=st.secrets[OPENAI_API_KEY])

if ""