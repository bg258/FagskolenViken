# **Del 1- Programmering**

## **Bibel applikasjon**
**Applikasjonen** som jeg har utviklet kan blant annet:
  * slå opp et vers
  * trekke et tilfeldig vers
  * sammenligne engelske oversettelser
  * mye mer...

I Innføring i dataanalyse bruker vi de samme bibelreferansene til å undersøke hvor mye ordantallet varierer mellom World English Bible (WEB) og King James Version (KJV). Dette er noe jeg har valgt som en del av oppgaven, da det kan være spennende åf inne forskjellene men også som dekker pensumet som vi har jobbet med utover året. 

## Kjør på Mac i VS Code
**NB:** Det er viktig å bemerke at jeg har utviklet koden min i en MAC. Her er det en oversikt over kommandoene for å få åpnet applikasjonen:

Åpne prosjektmappen som inneholder **`main.py`**. Ved første oppsett oppretter du miljøet og installerer pakkene fra terminalen:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

Start hovedprogrammet:

```bash
./.venv/bin/python main.py
```
Her vil programmet vise følgende meny

| Menyvalg | Hva skjer |
|---|---|
| 1–3 | Du kan velge fra åtte foreslåtte vers, søk etter en referanse eller les et tilfeldig forslag fra bible-api.com. |
| 4 | Les samme vers i en annen engelsk utgave fra API.Bible.|
| 5–6 | Bla opp etter tema - lagre et vers som favoritt - åpne en tidligere favoritt. |
| 7 | Søk etter et ord eller uttrykk i de lagrede verstekstene|
| 8 | Velg bok og kapittel for å lese versene som er lagret lokalt |
| 9 | Les en lagret verstekst og gjett referansen. |
| 0 | Avslutt. |

## Fra API til database og analyse
Kjør **`./.venv/bin/python hent_data.py`**
* Følgende kommando vil hente de åtte valgte versene i begge oversettelsene fra bible-api.com. Dette innebærer at vi har nettforbindelse. For denne delen trenger vi ingen API-nøkkel. Når vi har hentet denne informasjonen og alle svarene våre er kontrollert, lagrer vi svarene i en SQLite-fil med navn **`bibelapp.db`**
Kjør **`./.venv/bin/python analyser_data.py`**
* Følgende kommando vil lese de lagrede tekstene. Pandas vil telle ordene og setter WEB og KJV ved siden av hverandre for å gi oss en oversikt. Matplotlib tegner de samme tellingene i `ordantall.png`.

| Utvalg i den medfølgende databasen | WEB | KJV | Største forskjell for ett vers |
|---|---:|---:|---|
| 8 opprinnelige vers | 156 ord | 158 ord | 2 ord for både 1 Corinthians 13:4 og Hebrews 11:1 |
| 40 vers | 865 ord | 886 ord | 10 ord for Mark 11:23 |


## Kode og datagrunnlag
Her er en liten oversikt over hva filene våre egentlig gjør med sine respektive navn. 
* `main.py`leser menyvalget.
* `bible_api.py` henter vers fra bible-api.com
* `api_bible.py` finner utgaver og vers hos API.Bible.
   * Klientene arver HTTP-metoden `get_request()` fra `ApiBase` i `api_base.py`.
* De tre klassene i **`models.py`** lagrer feltene fra API-svarene
* **`databasemeny.py`** håndterer de lokale menyvalgene.
* **`database.py`** åpner SQLite og kan bygge databasen fra `skjema.sql` og de seks CSV-filene i `data/`. 
