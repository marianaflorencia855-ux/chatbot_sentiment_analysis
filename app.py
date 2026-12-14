"""Punto de entrada: streamlit run app.py"""
import streamlit as st
from langchain_core.exceptions import OutputParserException
from langchain_core.messages import AIMessage, HumanMessage
from pydantic import ValidationError

from src import config
from src.chains.chat import build_chat_chain
from src.chains.sentiment import build_sentiment_chain
from src.llm import get_llm
from src.ui.components import render_empty_state, render_header, render_sidebar
from src.ui.styles import inject_css

SENTIMENT_ICONS = {"positivo": "🟢", "negativo": "🔴", "neutro": "⚪"}

st.set_page_config(page_title=config.APP_TITLE, page_icon="◼", layout="centered")
inject_css()

st.session_state.setdefault("messages", [])
st.session_state.setdefault("sentiment_results", [])

settings = render_sidebar()
render_header(settings["provider"], settings["model"])


def show_sentiment(text: str, result) -> None:
    """Muestra en el chat el texto analizado y su resultado."""
    with st.chat_message("user"):
        st.markdown(text)
    with st.chat_message("assistant"):
        icon = SENTIMENT_ICONS[result.sentimiento]
        st.markdown(f"**{icon} {result.sentimiento.capitalize()}** · confianza {result.confianza:.0%}")
        st.caption(result.razon)


def run_chat() -> None:
    """Ejecuta el modo conversación: historial, entrada y respuesta en streaming."""
    if not st.session_state.messages:
        render_empty_state()

    for msg in st.session_state.messages:
        role = "user" if isinstance(msg, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.markdown(msg.content)

    if question := st.chat_input("Escribe tu mensaje..."):
        if not config.has_api_key(settings["provider"]):
            st.error("Configura tu API key en el archivo .env para continuar.")
            st.stop()

        with st.chat_message("user"):
            st.markdown(question)

        llm = get_llm(settings["provider"], settings["model"], settings["temperature"])
        chain = build_chat_chain(llm, settings["system_prompt"])

        with st.chat_message("assistant"):
            try:
                answer = st.write_stream(
                    chain.stream(
                        {
                            "system_prompt": settings["system_prompt"],
                            "personality": settings["personality"],
                            "history": st.session_state.messages,
                            "question": question,
                        }
                    )
                )
            except Exception as exc:
                detail = str(exc)
                if "503" in detail or "UNAVAILABLE" in detail:
                    st.error(
                        "El modelo está saturado en este momento (503). "
                        "Espera unos segundos y reintenta, o elige otro modelo en la barra lateral."
                    )
                else:
                    st.error("No se pudo obtener respuesta del modelo.")
                st.caption(f"Detalle: {type(exc).__name__}: {detail[:200]}")
                st.stop()

        st.session_state.messages += [HumanMessage(question), AIMessage(answer)]


def run_sentiment() -> None:
    """Ejecuta el modo de análisis de sentimientos."""
    if not st.session_state.sentiment_results:
        st.info("Escribe un texto (reseña, comentario, mensaje) y lo clasifico como positivo, negativo o neutro.")

    for text, result in st.session_state.sentiment_results:
        show_sentiment(text, result)

    if text := st.chat_input("Texto a analizar..."):
        if not config.has_api_key(settings["provider"]):
            st.error("Configura tu API key en el archivo .env para continuar.")
            st.stop()

        llm = get_llm(settings["provider"], settings["model"], settings["temperature"])
        chain = build_sentiment_chain(llm)
        try:
            with st.spinner("Analizando..."):
                result = chain.invoke({"text": text})
        except (ValidationError, OutputParserException) as exc:
            st.error(
                "El modelo devolvió una respuesta que no cumple el formato esperado. "
                "Intenta de nuevo o prueba con otro modelo."
            )
            st.caption(f"Detalle: {type(exc).__name__}")
            st.stop()
        show_sentiment(text, result)
        st.session_state.sentiment_results.append((text, result))


if settings["mode"] == "Chat":
    run_chat()
else:
    run_sentiment()
