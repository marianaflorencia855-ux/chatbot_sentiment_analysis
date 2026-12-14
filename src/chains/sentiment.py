"""Cadena de análisis de sentimientos con few-shot examples."""
from typing import Literal

from langchain_core.prompts import (
    ChatPromptTemplate,
    FewShotChatMessagePromptTemplate,
)
from pydantic import BaseModel, Field

from src import config


class SentimentResult(BaseModel):
    """Resultado de la clasificación de sentimiento."""
    sentimiento: Literal["positivo", "negativo", "neutro"]
    confianza: float = Field(ge=0, le=1, description="Confianza de 0 a 1")
    razon: str = Field(description="Justificación breve en español")


def build_examples() -> list[dict[str, str]]:
    """Valida cada ejemplo con SentimentResult y genera su JSON de salida."""
    examples = []
    for raw in config.SENTIMENT_EXAMPLES:
        result = SentimentResult(
            sentimiento=raw["sentimiento"], confianza=raw["confianza"], razon=raw["razon"]
        )
        examples.append({"input": raw["input"], "output": result.model_dump_json()})
    return examples


def build_few_shot_prompt() -> ChatPromptTemplate:
    """Construye el prompt con instrucciones, ejemplos few-shot y el texto del usuario."""
    example_prompt = ChatPromptTemplate.from_messages(
        [("human", "{input}"), ("ai", "{output}")]
    )
    few_shot = FewShotChatMessagePromptTemplate(
        example_prompt=example_prompt, examples=build_examples()
    )
    return ChatPromptTemplate.from_messages(
        [("system", config.SENTIMENT_SYSTEM_PROMPT), few_shot, ("human", "{text}")]
    )


def build_sentiment_chain(llm):
    """Construye la cadena que devuelve un SentimentResult."""
    return build_few_shot_prompt() | llm.with_structured_output(SentimentResult)
