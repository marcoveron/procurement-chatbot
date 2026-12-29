import streamlit as st
from main import answer_question

st.title("Chatbot de Licitaciones")

pregunta = st.chat_input("Ingrese su pregunta sobre licitaciones en español: ")

if pregunta != None:
    respuesta = answer_question(pregunta)
    st.chat_message("user").write(pregunta)
    st.chat_message("assistant").write(respuesta)

