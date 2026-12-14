"""Resumen y análisis de sentimientos en paralelo sobre un lote de reseñas."""

from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_openai import ChatOpenAI
import json
import re
from typing import Any
 
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
_WHITESPACE_RE = re.compile(r"\s+")
_CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_JSON_FENCE_RE = re.compile(r"```(?:json)?\s*([\s\S]*?)\s*```", re.IGNORECASE)

def preprocess_text(text: str) -> str:
    """Elimina caracteres de control y espacios sobrantes."""
    if not isinstance(text, str):
        return ""
    cleaned = _CONTROL_RE.sub("", text)
    cleaned = _WHITESPACE_RE.sub(" ", cleaned)
    return cleaned.strip()



preprocessor = RunnableLambda(preprocess_text)


def generate_summary(text: str) -> str:
    """Genera un resumen conciso del texto"""
    cleaned_text = preprocessor.invoke(text)
    prompt = f"Resume en una sola oración: {cleaned_text}"
    response = llm.invoke(prompt)
    return response.content



def _extract_json_dict(raw_text: str) -> dict[str, Any]:
    """Extrae el objeto JSON de la respuesta, con o sin bloque de código."""
    match = _JSON_FENCE_RE.search(raw_text)
    candidate = match.group(1) if match else raw_text.strip()
    data = json.loads(candidate)
    if not isinstance(data, dict):
        raise ValueError("La respuesta JSON no es un objeto")
    return data

summary_branch = RunnableLambda(generate_summary)

def analyze_sentiment(text: str) -> dict[str, str]:
    """Analiza el sentimiento y devuelve resultado estructurado"""
    cleaned_text = preprocessor.invoke(text)
    if not cleaned_text:
        return {"sentimiento": "neutro", "razon": "Texto vacío tras preprocesamiento"}

    prompt = (
        "Analiza el sentimiento del siguiente texto.\n"
        'Responde ÚNICAMENTE en formato JSON válido:\n'
        '{"sentimiento": "positivo|negativo|neutro", "razon": "justificación breve"}\n\n'
        f"Texto: {cleaned_text}"
    )

    response = llm.invoke(prompt)
    try:
        parsed = _extract_json_dict(response.content)
        sentimiento = str(parsed.get("sentimiento", "neutro")).lower().strip()
        if sentimiento not in {"positivo", "negativo", "neutro"}:
            sentimiento = "neutro"
        razon = str(parsed.get("razon", "")).strip() or "Sin justificación"
        return {"sentimiento": sentimiento, "razon": razon}
    except (json.JSONDecodeError, ValueError):
        return {"sentimiento": "neutro", "razon": "Error en análisis"}

sentiment_branch = RunnableLambda(analyze_sentiment)

def merge_results(data: dict[str, Any]) -> dict[str, str]:
    """Combina los resultados de ambas ramas en un formato unificado"""
    resumen = str(data.get("resumen", "")).strip()

    raw_sentimiento = data.get("sentimiento_data")
    if isinstance(raw_sentimiento, dict):
        sentimiento = str(raw_sentimiento.get("sentimiento", "neutro")).strip()
        razon = str(raw_sentimiento.get("razon", "")).strip()
    else:
        sentimiento = "neutro"
        razon = "Formato inválido en rama de sentimiento"

    return {
        "resumen": resumen,
        "sentimiento": sentimiento or "neutro",
        "razon": razon or "Sin justificación",
    }

merger = RunnableLambda(merge_results)

parallel_analysis = RunnableParallel({"resumen": summary_branch, "sentimiento_data": sentiment_branch})


chain = preprocessor | parallel_analysis | merger

reviews_batch = [
    "Excelente producto, muy satisfecho con la compra",
    "Terrible calidad, no lo recomiendo para nada",
    "Está bien, cumple su función básica pero nada especial"
]

resultado_batch = chain.batch(reviews_batch)

print(resultado_batch)


