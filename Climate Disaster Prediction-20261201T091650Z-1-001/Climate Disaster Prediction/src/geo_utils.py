import folium
import pandas as pd

def make_risk_map(df):
    m = folium.Map(location=[20.5, 78.9], zoom_start=5, tiles="CartoDB positron")
    colors = {"Low": "green", "Medium": "orange", "High": "red"}
    for _, row in df.iterrows():
        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=6, color=colors.get(row["risk"], "gray"),
            fill=True, fill_opacity=0.75,
            popup=f'{row["location"]}: {row["risk"]}'
        ).add_to(m)
    return m
