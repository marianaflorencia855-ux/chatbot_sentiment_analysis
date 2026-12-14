"""Ejemplo de composición de Runnables."""

from langchain_core.runnables import RunnableLambda

paso1 = RunnableLambda(lambda x: f"El número es: {x}")

def duplicar_texto(texto):
    """Devuelve una lista con el texto repetido dos veces."""
    return [texto] * 2

paso2 = RunnableLambda(duplicar_texto)

cadena = paso1 | paso2

resultado = cadena.invoke(5)
print(resultado)  





