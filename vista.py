import streamlit as st
import Modulo_login as ml
import Modulo_Materias as mt

st.set_page_config(page_title="Sistema Estudiantil", layout="wide")

if "logueado" not in st.session_state:
    st.session_state.logueado = False

if not st.session_state.logueado:
    ml.vista()
else:
    mt.vista()


