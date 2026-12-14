"""Ejemplo de cadena con PromptTemplate y OpenAI."""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

plantilla = PromptTemplate(
    input_variables=["nombre", "pregunta"],
    template="Pregunta: {pregunta}\nSaluda al usuario con su nombre. Nombre: {nombre}\nAsistente:",
)

chain = plantilla | llm

resultado = chain.invoke({
    "nombre": "Marcelo",
    "pregunta": "Hola, ¿cómo estás?",
})

print(resultado.content)