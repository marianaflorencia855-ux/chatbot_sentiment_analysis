"""Pruebas de la fábrica de modelos."""

import pytest

from src.llm import get_llm


def test_gemini_builds_with_temperature(monkeypatch):
    """Gemini se crea con el modelo y la temperatura pedidos."""
    monkeypatch.setenv("GOOGLE_API_KEY", "fake")
    llm = get_llm("Gemini", "gemini-3.8-flash", 0.3)
    assert type(llm).__name__ == "ChatGoogleGenerativeAI"
    assert llm.model.endswith("gemini-3.8-flash")
    assert llm.temperature == 0.3


def test_gemini_requires_api_key(monkeypatch):
    """Sin GOOGLE_API_KEY se lanza RuntimeError."""
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="GOOGLE_API_KEY"):
        get_llm("Gemini", "gemini-3.8-flash", 0.5)


def test_unknown_provider():
    """Un proveedor desconocido lanza ValueError."""
    with pytest.raises(ValueError):
        get_llm("Otro", "x", 0.5)
