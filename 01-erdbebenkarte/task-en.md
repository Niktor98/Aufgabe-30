# Current Earthquakes on a World Map

In the live coding session, you displayed a city as a marker on a Folium map. Now create a world map using current earthquake reports from the United States Geological Survey (USGS).

## Setup

Create and activate a virtual environment in the root of your cloned repository. Install `requests` and `folium` inside it.

```bash
python3 -m venv .venv
source .venv/bin/activate # only if your venv is not loaded
python3 -m pip install requests folium
```

## Task

1. Create `erdbeben.py` in this task folder. Use `requests` to fetch the current data every time the script runs. [USGS feed “All Earthquakes, Past Day”](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson)
2. Create a Folium world map. **Loop** through the `features` list. Inside the loop, create **one marker per earthquake** and add it to the same map. Clicking a marker should open a popup with the event title.
3. Save the map as `erdbeben.html`. Run `python3 erdbeben.py` from the task folder and open the generated HTML file in a browser. Check that several markers appear and that you can open their popups.

## Understanding the Data Structure

The USGS response is GeoJSON. The `features` list contains the events. Here is a shortened example with sample values. [USGS GeoJSON format documentation](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php)

```json
{
  "features": [
    {
      "geometry": { "coordinates": [142.1, 38.3, 25.0] },
      "properties": { "title": "M 4.2 - Example region", "mag": 4.2 }
    }
  ]
}
```

- `geometry.coordinates` contains `[longitude, latitude, depth]`. Folium expects `[latitude, longitude]` for the marker location.
- `properties.title` is the event title for the popup. `properties.mag` contains the magnitude for the bonus.

## Bonus – Size Circles by Magnitude

Replace the marker in your loop with a `folium.CircleMarker`. Multiply the magnitude by `2` to get the radius in pixels. A minimum radius of two pixels keeps very weak earthquakes and events with a missing magnitude visible. Adapt the variable names in the snippet to your code. [Folium CircleMarker documentation](https://python-visualization.github.io/folium/latest/user_guide/vector_layers/circle_and_circle_marker.html)

```python
magnitude = event["properties"]["mag"]
radius = 2
if magnitude is not None:
    radius = max(2, magnitude * 2)

folium.CircleMarker(
    location=[latitude, longitude],
    radius=radius,
    popup=title,
    fill=True,
).add_to(earthquake_map)
```


![Beispielseite](./image.png)