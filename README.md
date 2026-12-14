<img width="1322" height="766" alt="Captura de pantalla 2026-12-14 a las 12 29 05 p  m" src="https://github.com/user-attachments/assets/83201bef-188c-4658-93d0-4bfbdd6b7948" />


# Studio Chat

Chatbot con LangChain y Streamlit, compatible con OpenAI y Gemini. Tiene dos modos: conversación y análisis de sentimientos.

## Requisitos

- Python 3.10 o superior
- Una API key de [OpenAI](https://platform.openai.com/api-keys), de [Gemini](https://aistudio.google.com/apikey), o ambas

## Cómo lanzar la app

### 1. Clonar el repositorio

```bash
git clone https://github.com/marianaflorencia855-ux/chatbot_sentiment_analysis.git
cd chatbot_sentiment_analysis
```

### 2. Crear el entorno virtual

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las API keys

Crea un archivo `.env` en la raíz del proyecto. Basta con la clave del proveedor que vayas a usar:

```
OPENAI_API_KEY=tu_clave_de_openai
GOOGLE_API_KEY=tu_clave_de_gemini
```

No subas este archivo al repositorio; ya está en `.gitignore`.

### 5. Arrancar

```bash
streamlit run app.py
```

La app se abre en http://localhost:8501. Para detenerla, pulsa `Ctrl+C`.

## Uso

En la barra lateral eliges:

- **Modo:** `Chat` o `Sentimientos`
- **Proveedor y modelo:** OpenAI o Gemini
- **Personalidad e instrucciones del sistema** (solo en modo Chat)

## Problemas frecuentes

| Problema | Solución |
|---|---|
| `Falta OPENAI_API_KEY` o `GOOGLE_API_KEY` | Añade la clave al archivo `.env` y reinicia la app |
| `Port 8501 is not available` | Usa otro puerto: `streamlit run app.py --server.port 8502` |
| Error `503 UNAVAILABLE` | El modelo está saturado: reintenta en unos segundos o elige otro |

## Tests

```bash
pip install pytest
python -m pytest tests
```

No necesitan API keys reales.

## Estructura

```
app.py              # interfaz Streamlit (punto de entrada)
src/
  config.py         # proveedores, modelos y valores por defecto
  llm.py            # fábrica de modelos
  chains/           # cadenas de chat y de sentimientos
  ui/               # estilos y componentes
examples/           # scripts de ejemplo sencillos
lc_ejemplos/        # ejemplos de LangChain
tests/
```
