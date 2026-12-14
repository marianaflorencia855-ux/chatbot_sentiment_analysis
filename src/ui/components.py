"""Componentes reutilizables de la interfaz."""
import streamlit as st

from src import config


def render_header(provider: str, model: str) -> None:
    """Muestra el encabezado con el proveedor y el modelo activos."""
    st.markdown(
        f"""
        <div class="hero">
          <h1>{config.APP_TITLE}</h1>
          <p>{config.APP_SUBTITLE}</p>
          <span class="badge">{provider}</span><span class="badge soft">{model}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_empty_state() -> None:
    """Muestra el mensaje inicial cuando no hay conversación."""
    st.markdown(
        """
        <div class="empty">
          <h3>¿En qué puedo ayudarte hoy?</h3>
          <p>Escribe un mensaje abajo para comenzar la conversación.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> dict:
    """Dibuja la barra lateral y devuelve la configuración elegida."""
    with st.sidebar:
        st.markdown("## ◼ Ajustes")
        mode = st.radio("Modo", config.MODES, horizontal=True)
        provider = st.selectbox("Proveedor", list(config.PROVIDERS))
        model = st.selectbox("Modelo", config.PROVIDERS[provider]["models"])
        if mode == "Chat":
            personalidad = st.selectbox(
                "Personalidad del Asistente",
                list(config.PERSONALITIES),
                index=list(config.PERSONALITIES).index(config.DEFAULT_PERSONALITY),
            )
            temperature = config.PERSONALITIES[personalidad]["temperature"]
            st.metric(
                "Temperatura",
                f"{temperature:.1f}",
                help="Se ajusta automáticamente según la personalidad. Valores bajos: "
                "respuestas más precisas; valores altos: más creativas.",
            )
            system_prompt = st.text_area(
                "Instrucciones del sistema", config.DEFAULT_SYSTEM_PROMPT, height=130
            )
            style = config.PERSONALITIES[personalidad]["style"]
        else:
            temperature, system_prompt, style = 0.0, config.SENTIMENT_SYSTEM_PROMPT, ""
            st.caption("Temperatura fija en 0 para clasificar de forma consistente.")
        st.divider()
        if st.button("Nueva conversación" if mode == "Chat" else "Limpiar análisis"):
            st.session_state.messages = []
            st.session_state.sentiment_results = []
            st.rerun()
        if not config.has_api_key(provider):
            st.warning(f"Falta {config.PROVIDERS[provider]['env_key']} en tu .env")
    return {
        "mode": mode,
        "provider": provider,
        "model": model,
        "temperature": temperature,
        "personality": style,
        "system_prompt": system_prompt,
    }
