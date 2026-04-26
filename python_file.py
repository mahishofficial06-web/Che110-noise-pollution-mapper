import pandas as pd
import folium
import webbrowser

data = pd.read_csv("noise_data.csv")

m = folium.Map(location=[data['lat'].mean(), data['lon'].mean()], zoom_start=15)

for i in range(len(data)):
    folium.CircleMarker(
        location=[data.iloc[i]['lat'], data.iloc[i]['lon']],
        radius=8,
        color='red' if data.iloc[i]['noise'] > 70 else 'green',
        fill=True,
        fill_opacity=0.7,
        popup=f"{data.iloc[i]['place']} - {data.iloc[i]['noise']} dB"
    ).add_to(m)

m.save("noise_map.html")

webbrowser.open("noise_map.html")

print("Map opened successfully")