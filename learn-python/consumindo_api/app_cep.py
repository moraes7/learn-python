import streamlit as st
import pandas as pd
import requests

URL = "https://viacep.com.br/ws/{cep}/json/"

st.title("Buscar CEP")

cep = st.text_input("Digite o CEP")

if cep != "":
    try:
        resp = requests.get(URL.format(cep=cep))
        data = pd.DataFrame([resp.json()])
        st.dataframe(data)
    
    except Exception as err:
        st.error("ERRO! Entre com um CEP válido.")
