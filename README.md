# Hjemmesiden til Skiparken

Vanlige HTML-filer som GitHub Pages viser direkte. Norsk ligger i rotmappen og engelsk i `en/`.

- **Tekst:** endres i `kilde/bygg.py` (norsk) og `kilde/engelsk.py` (engelsk). Kjør så `python3 bygg.py .. <adressen til siden>` fra mappen `kilde`. Endringer rett i HTML-filene blir overskrevet neste gang.
- **YouTube-videoer:** lim inn ID-ene i `js/videoer.js`.
- **Søkemotorer:** holdes ute så lenge `PRØVE = True` i `kilde/bygg.py`. Sett den til `False` når siden er ferdig.
- Personvern, vilkår og nytt passord ligger på app.skitesting.com og hører ikke til her.
