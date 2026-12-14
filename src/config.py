"""Configuración central: proveedores, modelos y valores por defecto."""
import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

APP_TITLE = "Studio Chat"
APP_SUBTITLE = "Conversa con tu modelo de lenguaje"

PROVIDERS: dict[str, dict] = {
    "OpenAI": {
        "env_key": "OPENAI_API_KEY",
        "models": ["gpt-4o-mini", "gpt-4o"],
    },
    "Gemini": {
        "env_key": "GOOGLE_API_KEY",
        "models": ["gemini-3.5-flash-lite", "gemini-3.8-flash"],
    },
}

DEFAULT_SYSTEM_PROMPT = (
    "Eres un asistente claro, conciso y amable. Responde en español "
    "salvo que el usuario pida otro idioma."
)

PERSONALITIES: dict[str, dict] = {
    "Útil y amigable": {
        "temperature": 0.5,
        "style": "Sé útil, cercano y amable; explica con claridad y ofrece ayuda adicional.",
    },
    "Profesional y formal": {
        "temperature": 0.2,
        "style": "Usa un tono profesional y formal, con lenguaje preciso y estructurado.",
    },
    "Casual y relajado": {
        "temperature": 0.7,
        "style": "Habla de forma casual y relajada, como en una charla entre amigos.",
    },
    "Experto técnico": {
        "temperature": 0.1,
        "style": "Responde como un experto técnico: rigor, precisión, detalles y ejemplos concretos.",
    },
    "Creativo y divertido": {
        "temperature": 0.9,
        "style": "Sé creativo, ingenioso y divertido; usa metáforas, humor e ideas originales.",
    },
}
DEFAULT_PERSONALITY = "Útil y amigable"

MODES = ["Chat", "Sentimientos"]

SENTIMENT_SYSTEM_PROMPT = (
    "Eres un analizador de sentimientos. Clasifica el texto del usuario como "
    "'positivo', 'negativo' o 'neutro', indica tu confianza (0 a 1) y una razón "
    "breve en español. Considera la ironía y los textos mixtos."
)

SENTIMENT_EXAMPLES: list[dict] = [
    {"input": "Excelente producto, muy satisfecho con la compra.",
     "sentimiento": "positivo", "confianza": 0.97, "razon": "Elogia el producto y expresa satisfacción."},
    {"input": "Terrible calidad, no lo recomiendo para nada.",
     "sentimiento": "negativo", "confianza": 0.97, "razon": "Critica la calidad y desaconseja la compra."},
    {"input": "Llegó el martes dentro de una caja de cartón.",
     "sentimiento": "neutro", "confianza": 0.9, "razon": "Describe un hecho sin valoración."},
    {"input": "Está bien, cumple su función básica pero nada especial.",
     "sentimiento": "neutro", "confianza": 0.75, "razon": "Valoración tibia, ni elogio ni queja."},
    {"input": "La comida estaba rica, pero el servicio fue lentísimo y me fui molesta.",
     "sentimiento": "negativo", "confianza": 0.65, "razon": "Mezcla un elogio con una queja que pesa más en el cierre."},
    {"input": "¡Qué maravilla! Se rompió a los dos días.",
     "sentimiento": "negativo", "confianza": 0.9, "razon": "Ironía: el elogio es sarcástico y describe una falla."},
]


def has_api_key(provider: str) -> bool:
    """Indica si la API key del proveedor está definida en el entorno."""
    return bool(os.getenv(PROVIDERS[provider]["env_key"]))
