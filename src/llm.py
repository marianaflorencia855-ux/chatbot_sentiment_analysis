"""Fábrica de modelos de chat según el proveedor elegido."""
import os

from langchain_core.language_models.chat_models import BaseChatModel

from src import config


def get_llm(provider: str, model: str, temperature: float) -> BaseChatModel:
    """Crea el modelo de chat del proveedor elegido; falla si falta la API key."""
    if provider not in config.PROVIDERS:
        raise ValueError(f"Proveedor no soportado: {provider}")

    env_key = config.PROVIDERS[provider]["env_key"]
    api_key = os.getenv(env_key)
    if not api_key:
        raise RuntimeError(f"Falta {env_key} en tu .env")

    if provider == "OpenAI":
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=model, temperature=temperature, api_key=api_key)

    from langchain_google_genai import ChatGoogleGenerativeAI

    return ChatGoogleGenerativeAI(
        model=model,
        temperature=temperature,
        google_api_key=api_key,
        max_retries=5,
    )
