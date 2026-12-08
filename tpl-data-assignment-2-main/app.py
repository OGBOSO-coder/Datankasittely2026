import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from config import DATABASE_URL

st.set_page_config(page_title="Autotietokanta", layout="wide")
st.title("Autotietokanta & Suodatin")

#lataus
@st.cache_data
def load_data():
    engine = create_engine(DATABASE_URL)
    df = pd.read_sql("SELECT * FROM cars", con=engine)
    return df
try:
    df = load_data()
except Exception as e:
    st.error(f"Virhe tietokannan lukemisessa: {e}")
    st.stop()

# Sivupalkki
st.sidebar.header("Suodata autoja")

search_query = st.sidebar.text_input("Hae automallia tai merkkiä", placeholder="esim. Ferrari tai SF90")

makes = sorted(df["make"].dropna().unique())
selected_makes = st.sidebar.multiselect("Automerkki", options=makes)

engines = sorted(df["engine_type"].dropna().unique())
selected_engines = st.sidebar.multiselect("Moottorityyppi", options=engines)

fuels = sorted(df["fuel_type"].dropna().unique())
selected_fuels = st.sidebar.multiselect("Polttoaine", options=fuels)

min_hp, max_hp = int(df["hp"].min()), int(df["hp"].max())
hp_range = st.sidebar.slider("Hevosvoimat (hv)", min_value=min_hp, max_value=max_hp, value=(min_hp, max_hp))

#Logiikka
filtered_df = df.copy()

if search_query:
    filtered_df = filtered_df[
        filtered_df["model"].str.contains(search_query, case=False, na=False) |
        filtered_df["make"].str.contains(search_query, case=False, na=False)
    ]

if selected_makes:
    filtered_df = filtered_df[filtered_df["make"].isin(selected_makes)]

if selected_engines:
    filtered_df = filtered_df[filtered_df["engine_type"].isin(selected_engines)]

if selected_fuels:
    filtered_df = filtered_df[filtered_df["fuel_type"].isin(selected_fuels)]

filtered_df = filtered_df[(filtered_df["hp"] >= hp_range[0]) & (filtered_df["hp"] <= hp_range[1])]


col1, col2, col3 = st.columns(3)
col1.metric("Löydetyt autot", f"{len(filtered_df)} kpl")
col2.metric("Keskimääräiset tehot", f"{int(filtered_df['hp'].mean()) if not filtered_df.empty else 0} hv")
col3.metric("Tehokkain auto", f"{int(filtered_df['hp'].max()) if not filtered_df.empty else 0} hv")

st.dataframe(
    filtered_df[["make", "model", "engine_type", "hp", "fuel_type", "year"]],
    use_container_width=True,
    hide_index=True
)