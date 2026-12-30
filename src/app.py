import streamlit as st
from main import answer_question

st.title("Chatbot de Licitaciones")

if "messages" not in st.session_state:
    st.session_state.messages = []    

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

pregunta = st.chat_input("Ingrese su pregunta sobre licitaciones en español: ")

if pregunta != None:
    st.chat_message("user").write(pregunta)
    st.session_state.messages.append({"role": "user", "content": pregunta})
    respuesta = answer_question(pregunta, history=st.session_state.messages[-6:])
    st.chat_message("assistant").write(respuesta)
    st.session_state.messages.append({"role": "assistant", "content": respuesta})

