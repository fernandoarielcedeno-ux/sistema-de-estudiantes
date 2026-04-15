import streamlit as st
import sqlite3 as sql

def base_datos():
    return sql.connect("D:\\usuarios.db")

def validar_usuario(usuario, password):
    conn = base_datos()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario = ? AND passwoard = ?",
        (usuario, password)
    )

    resultado = cursor.fetchone()
    conn.close()
    return resultado

def vista():
    st.title("Bienvenido a nuestro sistema estudiantil")
    st.markdown("Ingresa tu Usuario y Contraseña")

    usuario = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")

    validar = None
    intentado = False

    if st.button("Ingresar al Sistema"):
        validar = validar_usuario(usuario, password)
        intentado = True

    if validar:
        st.success(f"Bienvenido {usuario}")
        st.session_state.logueado = True
        st.rerun()
    elif intentado and not validar:
        st.error("Error al iniciar sesión")




