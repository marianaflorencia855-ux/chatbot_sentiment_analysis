"""Cadena de conversación: prompt + modelo + parser."""
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


def build_chat_chain(llm: BaseChatModel, system_prompt: str):
    """Construye la cadena de conversación: prompt, modelo y parser de texto."""
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "{system_prompt}\n\nEstilo de respuesta: {personality}"),
            MessagesPlaceholder("history"),
            ("human", "{question}"),
        ]
    )
    return prompt | llm | StrOutputParser()
