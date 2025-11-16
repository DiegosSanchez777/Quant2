import streamlit as st

from ui.home import render_home
from ui.stock_page import render_stock_page
from ui.portfolio_page import render_portfolio_page


def main():
    # Configuración básica de la página
    st.set_page_config(
        page_title="App Quant Financiera",
        layout="wide"
    )

    # Render de la página de inicio, que controla el estado de "app_started"
    render_home()

    # Si el usuario aún no ha presionado "Comenzar", no mostramos el menú
    if not st.session_state.get("app_started", False):
        return

    # Menú principal en el sidebar
    st.sidebar.title("Menú principal")
    mode = st.sidebar.radio(
        "Selecciona una opción:",
        ("Analizar acción individual", "Analizar portafolio específico")
    )

    # Routing simple según la opción seleccionada
    if mode == "Analizar acción individual":
        render_stock_page()
    elif mode == "Analizar portafolio específico":
        render_portfolio_page()


if __name__ == "__main__":
    main()
