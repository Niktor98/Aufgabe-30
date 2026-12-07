# Aktuelle Erdbeben auf einer Weltkarte

Im Live-Coding habt ihr eine Stadt als Marker auf einer Folium-Karte angezeigt. Erstellt jetzt eine Weltkarte mit aktuellen Erdbebenmeldungen des United States Geological Survey (USGS).

## Vorbereitung

Erstellt und aktiviert im Hauptordner des geklonten Repositories eine virtuelle Umgebung. Installiert darin `requests` und `folium`.

```bash
python3 -m venv .venv
source .venv/bin/activate #nur falls venv nicht erkannt wird
python3 -m pip install requests folium
```

## Aufgabe

1. Legt in diesem Aufgabenordner die Datei `erdbeben.py` an. Ruft bei jedem Start des Skripts mit `requests` die aktuellen Daten ab. [USGS-Feed „All Earthquakes, Past Day“](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson)
2. Erstellt eine Folium-Weltkarte. Geht die Liste `features` in einer **Schleife** durch. Erzeugt darin **für jedes Erdbeben einen eigenen Marker** und fügt ihn zur selben Karte hinzu. Beim Anklicken soll das Popup den Ereignistitel anzeigen.
3. Speichert die Karte als `erdbeben.html`. Startet `python3 erdbeben.py` im Aufgabenordner und öffnet die erzeugte HTML-Datei im Browser. Prüft, ob mehrere Marker erscheinen und sich ihre Popups öffnen lassen.

## Hilfe zur Datenstruktur

Die Antwort des USGS ist GeoJSON. Die Liste `features` enthält die Ereignisse. Hier ist ein gekürzter Ausschnitt mit Beispielwerten. [USGS-Dokumentation zum GeoJSON-Format](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php)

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

- `geometry.coordinates` enthält `[Längengrad, Breitengrad, Tiefe]`. Folium erwartet für die Markerposition `[Breitengrad, Längengrad]`.
- `properties.title` ist der Ereignistitel für das Popup. `properties.mag` enthält die Magnitude für den Bonus.

## Bonus – Kreisgröße nach Magnitude

Ersetzt den Marker in eurer Schleife durch einen `folium.CircleMarker`. Multipliziert die Magnitude mit `2`, um den Radius in Pixeln zu bestimmen. Mit einem Mindestradius von zwei Pixeln bleiben auch sehr schwache Erdbeben und Ereignisse mit fehlender Magnitude sichtbar. Passt die Variablennamen im Ausschnitt an euren Code an. [Folium-Dokumentation zu CircleMarker](https://python-visualization.github.io/folium/latest/user_guide/vector_layers/circle_and_circle_marker.html)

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
