import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path
import json

# ==============================
# CONFIGURACIÓN INICIAL
# ==============================
st.set_page_config(page_title="MORTALIDAD COLOMBIA 2019", layout="wide")
st.title("📊 Análisis de Mortalidad en Colombia - 2019")
st.markdown("Esta aplicación permite explorar patrones de mortalidad en Colombia durante el año 2019 mediante diferentes visualizaciones interactivas.")

# ==============================
# CARGA DE DATOS
# ==============================
DATA_DIR = Path(__file__).parent / "data"

@st.cache_data
def load_data():
    df_mortalidad = pd.read_excel(DATA_DIR / "Anexo1.NoFetal2019_CE_15-03-23.xlsx")
    df_codigos = pd.read_excel(DATA_DIR / "Anexo2.CodigosDeMuerte_CE_15-03-23.xlsx")
    df_divipola = pd.read_excel(DATA_DIR / "Divipola_CE_.xlsx")
    return df_mortalidad, df_codigos, df_divipola

df, df_codigos, df_divipola = load_data()

# ==============================
# NORMALIZACIÓN DE DATOS
# ==============================
df_divipola = df_divipola.rename(columns={
    "COD_DEPARTAMENTO": "COD_DEPARTAMENTO",
    "DEPARTAMENTO": "DEPARTAMENTO",
    "COD_MUNICIPIO": "COD_MUNICIPIO",
    "MUNICIPIO": "MUNICIPIO"
})

# Unir mortalidad con Divipola
df_full = df.merge(df_divipola, on=["COD_DEPARTAMENTO", "COD_MUNICIPIO"], how="left")

# ==============================
# 1️⃣ MAPA: Muertes por departamento
# ==============================
st.subheader("🗺️ Distribución total de muertes por departamento")

map_data = df_full.groupby("DEPARTAMENTO").size().reset_index(name="Muertes")

# Cargar GeoJSON
with open(DATA_DIR / "colombia_departamentos.json", encoding="utf-8") as f:
    geojson = json.load(f)

try:
    fig_mapa = px.choropleth_mapbox(
        map_data,
        geojson=geojson,
        locations="DEPARTAMENTO",
        featureidkey="properties.NOMBRE_DPT",  # ⚠️ Ajusta si el campo no coincide
        color="Muertes",
        color_continuous_scale="Reds",
        mapbox_style="carto-positron",
        zoom=4,
        center={"lat": 4.5709, "lon": -74.2973},
        opacity=0.7,
        labels={"Muertes": "Total de muertes"}
    )
    st.plotly_chart(fig_mapa, use_container_width=True)
except Exception as e:
    st.error(f"No se pudo generar el mapa. Verifica el nombre del campo en el GeoJSON. Error: {e}")

# ==============================
# 2️⃣ GRÁFICO DE LÍNEAS: Muertes por mes
# ==============================
st.subheader("📈 Total de muertes por mes en Colombia")
muertes_mes = df.groupby("MES").size().reset_index(name="Total")
fig_lineas = px.line(muertes_mes, x="MES", y="Total", markers=True,
                     title="Muertes por mes", labels={"MES": "Mes", "Total": "Número de muertes"})
st.plotly_chart(fig_lineas, use_container_width=True)

# ==============================
# 3️⃣ GRÁFICO DE BARRAS: Ciudades más violentas
# ==============================
st.subheader("🔫 5 ciudades más violentas (homicidios)")
homicidios = df_full[df_full["MANERA_MUERTE"].str.contains("agresión", case=False, na=False)]
ciudades_violentas = homicidios.groupby("MUNICIPIO").size().reset_index(name="Homicidios")
top5 = ciudades_violentas.sort_values("Homicidios", ascending=False).head(5)
fig_bar_violencia = px.bar(top5, x="MUNICIPIO", y="Homicidios", color="MUNICIPIO",
                           title="5 ciudades con más homicidios")
st.plotly_chart(fig_bar_violencia, use_container_width=True)

# ==============================
# 4️⃣ GRÁFICO CIRCULAR: 10 ciudades con menor mortalidad
# ==============================
st.subheader("🟢 10 ciudades con menor mortalidad")
muertes_ciudad = df_full.groupby("MUNICIPIO").size().reset_index(name="Total")
bottom10 = muertes_ciudad.sort_values("Total", ascending=True).head(10)
fig_pie = px.pie(bottom10, names="MUNICIPIO", values="Total",
                 title="10 ciudades con menor mortalidad", hole=0.4)
st.plotly_chart(fig_pie, use_container_width=True)

# ==============================
# 5️⃣ TABLA: 10 principales causas de muerte
# ==============================
st.subheader("📋 10 principales causas de muerte")
if "COD_MUERTE" in df.columns:
    causas = df.groupby("COD_MUERTE").size().reset_index(name="Total")
    top10_causas = causas.sort_values("Total", ascending=False).head(10)
    st.dataframe(top10_causas)
else:
    st.warning("No se encontró la columna 'COD_MUERTE' en el archivo de mortalidad.")

# ==============================
# 6️⃣ BARRAS APILADAS: Muertes por sexo y departamento
# ==============================
st.subheader("🚻 Comparación de muertes por sexo en cada departamento")
sexo_dep = df_full.groupby(["DEPARTAMENTO", "SEXO"]).size().reset_index(name="Total")
fig_barras_apiladas = px.bar(sexo_dep, x="DEPARTAMENTO", y="Total", color="SEXO",
                             title="Muertes por sexo y departamento")
st.plotly_chart(fig_barras_apiladas, use_container_width=True)

# ==============================
# 7️⃣ HISTOGRAMA: Distribución por grupo de edad (mejorado)
# ==============================
st.subheader("📊 Distribución de muertes por grupos de edad")

# Mapeo de grupos etarios a nombres descriptivos
grupo_labels = {
    0: 'Mortalidad neonatal (<1 mes)',
    1: 'Mortalidad neonatal (<1 mes)',
    2: 'Mortalidad neonatal (<1 mes)',
    3: 'Mortalidad neonatal (<1 mes)',
    4: 'Mortalidad neonatal (<1 mes)',
    5: 'Mortalidad infantil (1-11 meses)',
    6: 'Mortalidad infantil (1-11 meses)',
    7: 'Primera infancia (1-4 años)',
    8: 'Primera infancia (1-4 años)',
    9: 'Niñez (5-14 años)',
    10: 'Niñez (5-14 años)',
    11: 'Adolescencia (15-19 años)',
    12: 'Juventud (20-29 años)',
    13: 'Juventud (20-29 años)',
    14: 'Adultez temprana (30-44 años)',
    15: 'Adultez temprana (30-44 años)',
    16: 'Adultez temprana (30-44 años)',
    17: 'Adultez intermedia (45-59 años)',
    18: 'Adultez intermedia (45-59 años)',
    19: 'Adultez intermedia (45-59 años)',
    20: 'Vejez (60-84 años)',
    21: 'Vejez (60-84 años)',
    22: 'Vejez (60-84 años)',
    23: 'Vejez (60-84 años)',
    24: 'Vejez (60-84 años)',
    25: 'Longevidad (85+ años)',
    26: 'Longevidad (85+ años)',
    27: 'Longevidad (85+ años)',
    28: 'Longevidad (85+ años)',
    29: 'Edad desconocida'
}

df["GRUPO_ETARIO_NOMBRE"] = df["GRUPO_EDAD1"].map(grupo_labels).fillna("Sin información")

# Calcular frecuencias
hist_data = df["GRUPO_ETARIO_NOMBRE"].value_counts().reset_index()
hist_data.columns = ["Grupo etario", "Total"]

# Orden lógico de los grupos
orden = [
    'Mortalidad neonatal (<1 mes)',
    'Mortalidad infantil (1-11 meses)',
    'Primera infancia (1-4 años)',
    'Niñez (5-14 años)',
    'Adolescencia (15-19 años)',
    'Juventud (20-29 años)',
    'Adultez temprana (30-44 años)',
    'Adultez intermedia (45-59 años)',
    'Vejez (60-84 años)',
    'Longevidad (85+ años)',
    'Edad desconocida'
]

hist_data["Grupo etario"] = pd.Categorical(hist_data["Grupo etario"], categories=orden, ordered=True)
hist_data = hist_data.sort_values("Grupo etario")

# Gráfico mejorado
fig_hist = px.bar(
    hist_data,
    x="Grupo etario",
    y="Total",
    color="Grupo etario",
    color_discrete_sequence=px.colors.qualitative.Pastel,
    title="Distribución de muertes por grupo de edad (2019)"
)

fig_hist.update_layout(
    xaxis_title="Grupo etario",
    yaxis_title="Número de muertes",
    xaxis_tickangle=-45,
    plot_bgcolor="white",
    showlegend=False
)

st.plotly_chart(fig_hist, use_container_width=True)

