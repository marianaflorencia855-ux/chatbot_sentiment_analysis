"""Pruebas de la cadena de conversación."""

from langchain_core.language_models.fake_chat_models import FakeListChatModel

from src.chains.chat import build_chat_chain


def test_chain_returns_text():
    """La cadena devuelve el texto del modelo."""
    chain = build_chat_chain(FakeListChatModel(responses=["hola"]), "sys")
    out = chain.invoke({"system_prompt": "sys", "personality": "formal", "history": [], "question": "hi"})
    assert out == "hola"
