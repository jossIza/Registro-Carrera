import streamlit as st
st.title("Formulario De Registro Estudiantil IP-2026")

nombre= st.text_input("Nombre completo")
edad= st.number_input("Edad", min_value=0, max_value=80)
carrera= st.selectbox("Carrera", ["Ingenieria en computacion", "Diseño web", "Tecnico en informatica"])
comentario= st.text_area("Comentario adicional (opcional)")

if st.button("Enviar"):
    st.write("Datos Registrados por el usuario: ")
    st.write(f"**Nombre Completo**: {nombre}")
    st.write(f"**Edad del estudiante**: {edad}")
    st.write(f"**Carrera seleccionada**: {carrera}")
    st.write(f"**Comentario**: {comentario}")
    st.success("Formulario enviado con exito")
