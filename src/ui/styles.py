"""CSS personalizado: paleta gris / blanco / negro, estilo moderno."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
  --bg: #ECEDEF;
  --card: #FFFFFF;
  --ink: #111111;
  --muted: #6B6F76;
  --line: #DADCE0;
  --dark: #111214;
  --dark-2: #1C1E21;
}

html, body, [class*="css"], .stApp { font-family: 'Inter', sans-serif; }
.stApp { background: var(--bg); color: var(--ink); }
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 820px; padding-top: 2.2rem; padding-bottom: 6rem; }

section[data-testid="stSidebar"] { background: var(--dark); border-right: none; }
section[data-testid="stSidebar"] * { color: #E8E9EB; }
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 { color: #fff; letter-spacing: -0.02em; }
section[data-testid="stSidebar"] label p { color: #9A9EA5 !important; font-size: .78rem;
  text-transform: uppercase; letter-spacing: .08em; font-weight: 600; }
section[data-testid="stSidebar"] div[data-baseweb="select"] > div,
section[data-testid="stSidebar"] textarea,
section[data-testid="stSidebar"] input {
  background: var(--dark-2) !important; border: 1px solid #2B2E33 !important;
  border-radius: 10px !important; color: #fff !important; }
section[data-testid="stSidebar"] hr { border-color: #2B2E33; }
section[data-testid="stSidebar"] .stButton > button {
  background: #fff; color: var(--ink); border: none; border-radius: 10px;
  font-weight: 600; width: 100%; transition: all .15s ease; }
section[data-testid="stSidebar"] .stButton > button:hover { background: #D6D8DC; transform: translateY(-1px); }
section[data-testid="stSidebar"] .stButton > button p { color: var(--ink) !important; }

.hero { margin-bottom: 1.6rem; }
.hero h1 { font-size: 2.1rem; font-weight: 700; letter-spacing: -0.035em; margin: 0; color: var(--ink); }
.hero p { color: var(--muted); margin: .25rem 0 0; font-size: 1rem; }
.badge { display: inline-block; background: var(--ink); color: #fff; font-size: .72rem;
  font-weight: 600; padding: .22rem .65rem; border-radius: 999px; margin-top: .8rem;
  letter-spacing: .03em; }
.badge.soft { background: #D9DBDF; color: var(--ink); margin-left: .35rem; }

.empty { background: var(--card); border: 1px solid var(--line); border-radius: 18px;
  padding: 2.2rem; text-align: center; box-shadow: 0 1px 2px rgba(0,0,0,.04); }
.empty h3 { margin: 0 0 .3rem; font-weight: 600; letter-spacing: -0.02em; }
.empty p { color: var(--muted); margin: 0; }

div[data-testid="stChatMessage"] { background: var(--card); border: 1px solid var(--line);
  border-radius: 16px; padding: 1rem 1.2rem; margin-bottom: .75rem;
  box-shadow: 0 1px 2px rgba(0,0,0,.04); }
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
  background: var(--dark); border-color: var(--dark); }
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) * { color: #F2F3F5; }

div[data-testid="stChatInput"] { background: var(--card); border: 1px solid var(--line);
  border-radius: 16px; box-shadow: 0 8px 24px rgba(0,0,0,.08); }
div[data-testid="stChatInput"] textarea { color: var(--ink); }
div[data-testid="stChatInput"] button { background: var(--ink); color: #fff; border-radius: 10px; }
</style>
"""


def inject_css() -> None:
    """Inyecta la hoja de estilos en la página."""
    st.markdown(CSS, unsafe_allow_html=True)
