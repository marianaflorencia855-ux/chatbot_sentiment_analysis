"""Ejemplo mínimo: una pregunta a un modelo de Gemini."""

from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model_name="gemini-3.8-flash", temperature=0.7)

pregunta = "En que año llego el ser humano a la luna?"

print("Pregunta: ", pregunta)

respuesta = llm.invoke(pregunta)

print("Respuesta: ", respuesta.content)