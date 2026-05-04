import streamlit as st
import plotly.express as px
import pandas as pd

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

st.title("Ejemplo de Gráfico Radial en Streamlit")

# 1. Crear datos de ejemplo (formato largo o polar)
df = pd.DataFrame(dict(
    r=[1, 5, 2, 2, 3],
    theta=['Habilidad A', 'Habilidad B', 'Habilidad C', 
           'Habilidad D', 'Habilidad E']
))

# 2. Crear el gráfico polar (radar) con Plotly Express
fig = px.line_polar(df, r='r', theta='theta', line_close=True)
fig.update_traces(fill='toself') # Rellenar el área

# 3. Mostrar el gráfico en Streamlit
st.plotly_chart(fig)
