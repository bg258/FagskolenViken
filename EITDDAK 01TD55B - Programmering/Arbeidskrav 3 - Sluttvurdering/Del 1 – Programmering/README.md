# Arbeidskrav 2 - Programmering

## Bibelappen og databasetillegget

Med bibelappen kan du slå opp et vers, trekke et tilfeldig vers eller sammenligne engelske oversettelser. I Innføring i dataanalyse bruker vi de samme bibelreferansene til å undersøke hvor mye ordantallet varierer mellom World English Bible (WEB) og King James Version (KJV).

## Kjør på Mac i VS Code

Åpne prosjektmappen som inneholder `main.py`. Bruk Python 3.10 eller nyere. Ved første oppsett oppretter du miljøet og installerer pakkene fra terminalen:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

Start hovedprogrammet:

```bash
./.venv/bin/python main.py
```

| Menyvalg | Hva skjer |
|---|---|
| 1–3 | Velg fra åtte foreslåtte vers, søk etter en referanse eller les et tilfeldig forslag fra bible-api.com. |
| 4 | Les samme vers i en annen engelsk utgave fra API.Bible. Legg din egen nøkkel i en lokal `.env` som `API_BIBLE_KEY=din_nokkel`. Se `.env.example`. |
| 5–6 | Bla etter tema, lagre et vers som favoritt eller åpne en tidligere favoritt. |
| 7 | Søk etter et ord eller uttrykk i de lagrede verstekstene, for eksempel `hope`. |
| 8 | Velg bok og kapittel for å lese versene som finnes lokalt. |
| 9 | Les en lagret verstekst og gjett referansen. |
| 0 | Avslutt. |

## Fra API til database og analyse

1. Kjør `./.venv/bin/python hent_data.py` for å hente de åtte valgte versene i begge oversettelsene fra bible-api.com. Importen krever nettforbindelse og bruker ingen API-nøkkel. Når alle 16 svar er kontrollert, lagres de i SQLite-filen `bibelapp.db`. Gjentatt import oppdaterer de samme radene.
2. Kjør `./.venv/bin/python analyser_data.py` for å lese de lagrede tekstene. Pandas teller ordene og setter WEB og KJV ved siden av hverandre for hver referanse. Matplotlib tegner de samme tellingene i `ordantall.png`.

Den medfølgende databasen gjør det mulig å kjøre analysen straks pakkene er installert. Legg til `--alle` etter skriptnavnet for å importere eller analysere alle 40 referansene. Figuren for hele utvalget lagres som `ordantall_alle.png`.

| Utvalg i den medfølgende databasen | WEB | KJV | Største forskjell for ett vers |
|---|---:|---:|---|
| 8 opprinnelige vers | 156 ord | 158 ord | 2 ord for både 1 Corinthians 13:4 og Hebrews 11:1 |
| 40 vers | 865 ord | 886 ord | 10 ord for Mark 11:23 |

Et ord er en tekstbit avgrenset av blanktegn. Resultatene gjelder disse håndplukkede versene.

## Kode og datagrunnlag

`main.py` leser menyvalget. `bible_api.py` henter vers fra bible-api.com, og `api_bible.py` finner utgaver og vers hos API.Bible. Klientene arver HTTP-metoden `get_request()` fra `ApiBase` i `api_base.py`. De tre klassene i `models.py` lagrer feltene fra API-svarene. For eksempel setter `BibleVerse` sammen boknavn, kapittel og versnummer til en lesbar referanse.

`databasemeny.py` håndterer de lokale menyvalgene. `database.py` åpner SQLite og kan bygge databasen fra `skjema.sql` og de seks CSV-filene i `data/`. Kjør `./.venv/bin/python database.py` for å se SQLite-versjonen og antall rader i hver tabell. Startdatabasen inneholder seks temaer, åtte bøker, 40 referanser, to oversettelser, 80 verstekster og en tom favorittliste.

Relasjonene er tegnet i `dokumentasjon/relasjoner.png`. Kjør disse spørringene fra prosjektmappen med SQLite-kommandolinjeverktøyet:

```bash
sqlite3 -readonly -header -column bibelapp.db < sql/01_indre_join.sql
sqlite3 -readonly -header -column bibelapp.db < sql/02_ytre_join.sql
```

Den første spørringen gir åtte referanser med to tekster hver. Det er de samme åtte radene som vises i standardanalysen. Den andre teller vers for hvert tema. Temaet «Takknemlighet» vises med null fordi en `LEFT JOIN` også tar med temaer uten vers.

**Datakilder og KI-bruk.** Verstekstene og kontrollen av dem er beskrevet i [data/Kilder.md](data/Kilder.md). ChatGPT har bidratt til databasetillegget, menyvalg 5–9, import og analyse, SQL-spørringene og dokumentasjonen.
