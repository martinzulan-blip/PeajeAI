import streamlit as st
import google.generativeai as genai
import os

# Configuramos la página
st.title("Gestión de Cierres de Peaje")
api_key = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=api_key)

# Aquí pegas las instrucciones que tienes en AI Studio
prompt_sistema = "Actúa como un experto en gestión de peajes... (tu prompt aquí)"

entrada = st.text_area("Introduce los datos del cierre parcial:")

if st.button("Procesar Cierre"):
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content(f"{prompt_sistema}\n\nDatos: {entrada}")
    st.write(response.text)
