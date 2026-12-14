"""Ejemplo mínimo: una pregunta a un modelo de OpenAI."""

from langchain_openai import ChatOpenAI 
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)

pregunta = "En que año llego el ser humano a la luna?"

print("Pregunta: ", pregunta)

respuesta = llm.invoke(pregunta)

print("Respuesta: ", respuesta.content)

