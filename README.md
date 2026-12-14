# Studio Chat

Chatbot con LangChain + Streamlit (OpenAI y Gemini).

## Estructura
```
app.py              # interfaz Streamlit (punto de entrada)
src/
  config.py         # proveedores, modelos, valores por defecto
  llm.py            # fábrica de modelos
  chains/chat.py    # prompt | llm | parser
  ui/styles.py      # CSS (gris / blanco / negro)
  ui/components.py  # sidebar, header, estado vacío
.streamlit/config.toml  # tema
examples/           # scripts hello_world originales
tests/
```

## Uso
```
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # y añade tus API keys
streamlit run app.py
```
