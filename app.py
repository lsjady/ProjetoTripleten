import streamlit as st
import pandas as pd
import plotly.express as px

# cabeçalho
st.header("🚗 Análise de Anúncios de Carros")

# carregar dados
car_data = pd.read_csv('vehicles.csv')

# checkboxes
build_hist = st.checkbox('Mostrar histograma')
build_scatter = st.checkbox('Mostrar gráfico de dispersão')

# histograma
if build_hist:
    st.write('Histograma da quilometragem (odometer)')
    fig = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig, use_container_width=True)

# dispersão
if build_scatter:
    st.write('Gráfico de dispersão: odometer vs price')
    fig = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig, use_container_width=True)
    