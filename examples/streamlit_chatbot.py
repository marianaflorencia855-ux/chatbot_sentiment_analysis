"""Ejemplo de chatbot sencillo con Streamlit y LangChain."""

from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
import streamlit as st


st.set_page_config(page_title="Chatbot con Streamlit y LangChain", page_icon="🤖")
st.title("Chatbot con Streamlit y LangChain")
st.markdown("Este es un ejemplo de un chatbot simple utilizando Streamlit y LangChain.")


chat_model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5)


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    if isinstance(message, SystemMessage):
        continue
    role = "Asistente" if isinstance(message, AIMessage) else "Usuario"


    with st.chat_message(role):
        st.markdown(message.content)
    

pregunta = st.chat_input("Escribe tu pregunta aquí...")

if pregunta:
    with st.chat_message("Usuario"):
        st.markdown(pregunta)

    st.session_state.messages.append(HumanMessage(content=pregunta))
    

    respuesta = chat_model.invoke(st.session_state.messages)  
    st.session_state.messages.append(AIMessage(content=respuesta.content))

    with st.chat_message("Asistente"):
      st.markdown(respuesta.content)

    st.session_state.messages.append(respuesta)

