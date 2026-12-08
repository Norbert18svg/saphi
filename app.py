import pathlib
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SAPHICON — Cultura sáfica y arte disidente",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta el header, menú, footer y márgenes por defecto de Streamlit para que la web ocupe el 100% de la pantalla
st.markdown(
    """
    <style>
        #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
            display: none !important;
        }
        .stApp {
            background-color: #0A0A0A;
            margin: 0;
            padding: 0;
            overflow: hidden;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            position: fixed;
            inset: 0;
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
            margin: 0 !important;
            padding: 0 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Busca el archivo HTML en el mismo directorio que app.py
base_dir = pathlib.Path(__file__).parent
html_path = base_dir / "saphi 1.1.html"

if not html_path.exists():
    st.error(f"No se encontró el archivo '{html_path.name}' en la misma carpeta que app.py.")
    st.stop()

html_content = html_path.read_text(encoding="utf-8")

# Renderiza el sitio completo a pantalla completa permitiendo scroll interno
components.html(html_content, height=1000, scrolling=True)
