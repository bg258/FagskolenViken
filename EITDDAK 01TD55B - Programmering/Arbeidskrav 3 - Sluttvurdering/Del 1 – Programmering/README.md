# Arbeidskrav 2 - Programmering

Bibelappen har en terminalmeny for å lese og sammenligne bibelvers. Den opprinnelige verslisten og menyvalg 1–4 ligger i `main.py`. Menyvalg 5–9 bruker den lokale SQLite-databasen.

## Start i VS Code på Mac

Pakk ut ZIP-filen og åpne mappen med `main.py`. I terminalen i denne mappen:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python main.py
```

Hvis du allerede har opprettet et virtuelt miljø i mappen, kan du starte med installasjonskommandoen. Menyvalg 4 bruker en privat nøkkel fra API.Bible. Kopier `.env.example` til `.env`, og sett `API_BIBLE_KEY` på egen maskin.

## Bruk databasen

- **5 – Browse local library by theme (offline).** Velg tema og vers for å lese både WEB og KJV. Skriv `y` for å lagre verset som favoritt.
- **6 – My favorites (offline).** Åpne et lagret vers. Du kan også fjerne det. Favoritter beholdes når appen lukkes.

- **7 – Search the saved verse texts (offline).** Skriv et engelsk ord eller uttrykk, for eksempel `hope` eller `is patient`. Søket finner tekst som inneholder søkeuttrykket og viser hvilke utgaver som har treff. Velg en referanse for å lese begge tekstene.
- **8 – Read by book and chapter (offline).** Velg bok og kapittel fra de nummererte listene. De lagrede versene vises i versrekkefølge, med utgave ved hver tekst.
- **9 – Verse quiz (offline).** Les en tilfeldig lagret verstekst, velg én av tre ulike referanser og få fasiten. Velg 9 igjen for en ny runde.

`databasemeny.py` håndterer menyvalg 5–9. `database.py` åpner `bibelapp.db` og bygger den fra CSV-filene hvis den mangler. Den medfølgende databasen starter med 40 versreferanser, 80 verstekster og en tom favorittliste. De seks tabellene er definert i `skjema.sql`. SQL-spørringene ligger i `sql/`, og diagrammet ligger i `dokumentasjon/relasjoner.png`. Kildene til tekstene er oppgitt i `data/Kilder.md`.

## Kontroll og analyse

```bash
./.venv/bin/python database.py
sqlite3 -readonly -header -column bibelapp.db < sql/02_ytre_join.sql
```

Den første kommandoen viser SQLite-versjonen og antall rader i hver tabell. Den andre viser alle temaer og antall vers per tema.

Fra prosjektmappen kan du også kjøre `./.venv/bin/python hent_data.py` for å oppdatere de åtte opprinnelige versene i begge oversettelser fra bible-api.com. `./.venv/bin/python analyser_data.py` analyserer de lagrede tekstene og lager `ordantall.png`. Legg til `--alle` på en av kommandoene for å bruke alle 40 referansene.

## Bidrag

ChatGPT har bidratt med tilpasning av dataklassene og den abstrakte API-klassen, utvidelsen for SQLite, menyvalgene for lokal lesing, favoritter, tekstsøk, kapittelvisning og quiz, analyseprogrammene og kjøreveiledningen. Verstekstene kommer fra kildene oppgitt sammen med CSV-filene.
