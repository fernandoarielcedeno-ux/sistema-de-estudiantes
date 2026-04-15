import streamlit as st
import sqlite3 as sql

def base_datos():
    return sql.connect("D:/usuarios.db")

def registrar_curso(nombre, matricula, curso):
    conn = base_datos()
    cursor = conn.cursor()

    cursor.execute(
        f"INSERT INTO {curso} (nombre, matricula) VALUES (?, ?)",
        (nombre, matricula)
    )

    conn.commit()
    conn.close()

def vista():
    st.title("Elige un Curso")

    nombre = st.text_input("Nombre del estudiante")
    matricula = st.text_input("Matrícula")

    curso = st.selectbox(
        "Selecciona el curso",
        ("Matematicas", "Espanol", "Ingles")
    )

    if st.button("Registrar"):
        if nombre and matricula:
            registrar_curso(nombre, matricula, curso)
            st.success(f"Alumno registrado en {curso}")
        else:
            st.error("Completa todos los campos")



    
                