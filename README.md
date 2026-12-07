# Tagesaufgaben – Python-Rückblick und Ausblick

Heute übertragt ihr das Live-Coding mit Folium auf aktuelle Erdbebendaten. Danach recherchiert ihr zwei Python-Datenstrukturen und übt mit kurzen Coding-Challenges weiter.

## Lernstrecke

1. **Erdbebenkarte** – Ladet aktuelle USGS-Daten und zeigt jedes Erdbeben als Marker auf einer Weltkarte. [Deutsch](01-erdbebenkarte/task-de.md) · [English](01-erdbebenkarte/task-en.md)
2. **Tupel und Sets** – Recherchiert, wie sich beide Datenstrukturen verhalten und wann ihr sie verwenden könnt. [Deutsch](02-tupel-und-sets/task-de.md) · [English](02-tupel-und-sets/task-en.md)
3. **Python auf Edabit** – Erstellt ein Konto und probiert kurze Python-Challenges aus. [Deutsch](03-edabit/task-de.md) · [English](03-edabit/task-en.md)

## Arbeitsablauf

Ersetzt `URL_DES_REPOSITORIES` durch die URL eures GitHub-Repositories und wechselt auf den vorbereiteten Branch `solution`.

```bash
git clone URL_DES_REPOSITORIES ILP-30-recap
cd ILP-30-recap
git switch solution
```

Die Befehle für die virtuelle Umgebung und die Paketinstallation stehen in Aufgabe 1. Wechselt nach der Bearbeitung zurück in den Hauptordner des geklonten Repositories. Fügt euer Python-Skript und eure Rechercheantworten zum Commit hinzu und pusht auf `solution`.

```bash
git add 01-erdbebenkarte/erdbeben.py 02-tupel-und-sets/antworten.md
git commit -m "Tagesaufgaben"
git push -u origin solution
```
