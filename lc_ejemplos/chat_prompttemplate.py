"""Ejemplo de ChatPromptTemplate."""

from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate.from_messages([
    ("system", "Eres un experto en marketing y ventas. Sugiere un slogan atractivo y memorable para el siguiente producto: {producto}"),
    ("user", "{producto}")
])

producto = "Zapatos deportivos de alta calidad"
mensajes = chat_template.format_messages(producto=producto)

for m in mensajes:
    print(f"{m.type}: {m.content}")





