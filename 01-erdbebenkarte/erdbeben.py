import requests
import folium

url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"

response = requests.get(url)
data = response.json()

earthquake_map = folium.Map(location=[20, 0], zoom_start=2)

features = data["features"]

for event in features:
    coordinates = event["geometry"]["coordinates"]
    longitude = coordinates[0]
    latitude = coordinates[1]
    title = event["properties"]["title"]
    magnitude = event["properties"]["mag"]

    radius = 2
    if magnitude is not None:
        radius = max(2, magnitude * 2)

    folium.CircleMarker(
        location=[latitude, longitude],
        radius=radius,
        popup=title,
        fill=True
    ).add_to(earthquake_map)

earthquake_map.save("erdbeben.html")