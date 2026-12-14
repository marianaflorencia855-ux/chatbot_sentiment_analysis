"""Ejemplo de PromptTemplate."""

from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    template="Eres un experto en marketing y ventas. Sugiere un slogan atractivo y memorable para el siguiente producto: {producto}",
    input_variables=["producto"]
  
)

prompt_lleno = template.format(producto="Zapatos deportivos de alta calidad")

print(prompt_lleno)



