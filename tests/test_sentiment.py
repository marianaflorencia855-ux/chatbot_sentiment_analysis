"""Pruebas del análisis de sentimientos."""

import pytest
from langchain_core.runnables import RunnableLambda
from pydantic import ValidationError

from src import config
from src.chains.sentiment import (
    SentimentResult,
    build_examples,
    build_few_shot_prompt,
    build_sentiment_chain,
)


class FakeStructuredLLM:
    """Modelo falso que devuelve un resultado estructurado fijo."""
    def with_structured_output(self, schema):
        """Devuelve un Runnable que instancia el esquema recibido."""
        return RunnableLambda(
            lambda _: schema(sentimiento="positivo", confianza=0.9, razon="ok")
        )


def test_prompt_contains_examples():
    """El prompt incluye el sistema, los ejemplos y el texto del usuario."""
    msgs = build_few_shot_prompt().invoke({"text": "hola"}).to_messages()
    assert len(msgs) == 2 + 2 * len(config.SENTIMENT_EXAMPLES)
    assert msgs[-1].content == "hola"
    assert "{" in msgs[2].content


def test_examples_are_valid_and_roundtrip():
    """Los ejemplos cumplen el esquema de SentimentResult."""
    examples = build_examples()
    assert len(examples) == len(config.SENTIMENT_EXAMPLES)
    for ex in examples:
        SentimentResult.model_validate_json(ex["output"])


def test_chain_returns_structured_result():
    """La cadena devuelve un SentimentResult."""
    out = build_sentiment_chain(FakeStructuredLLM()).invoke({"text": "genial"})
    assert isinstance(out, SentimentResult)
    assert out.sentimiento == "positivo"


@pytest.mark.parametrize("confianza", [-0.1, 1.2])
def test_rejects_confidence_out_of_range(confianza):
    """La confianza fuera de 0 a 1 se rechaza."""
    with pytest.raises(ValidationError):
        SentimentResult(sentimiento="positivo", confianza=confianza, razon="x")


def test_rejects_unknown_sentiment():
    """Un sentimiento no permitido se rechaza."""
    with pytest.raises(ValidationError):
        SentimentResult(sentimiento="feliz", confianza=0.5, razon="x")
