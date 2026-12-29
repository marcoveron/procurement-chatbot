import streamlit as st
from main import answer_question

st.title("Chatbot de Licitaciones")

pregunta = st.chat_input("Ingrese su pregunta sobre licitaciones en español: ")

if pregunta != None:
    st.chat_message("user").write(pregunta)
    respuesta = answer_question(pregunta)
    st.chat_message("assistant").write(respuesta)

