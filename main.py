import streamlit as st
from app import data_chat, main

st.set_page_config(
    page_title="DataPilot",
    page_icon=":material/analytics:",
    layout="wide",
)

st.navigation([
    st.Page(main, title="Painel", icon=":material/space_dashboard:"),
    st.Page(data_chat, title="Converse com os dados", icon=":material/forum:"),
]).run()