# Bibelappen – Programmering 1

## Project Purpose and Justification

Jeg valgte å lage en bibelapp fordi jeg er interessert i Bibelen og ville bruke Python til noe jeg selv kunne ha nytte av. Målet var å gjøre det enkelt å finne et vers og se hvordan det er formulert i ulike engelske oversettelser. Appen er laget for lesere som kjenner en bibelreferanse, og for dem som bare husker noen ord fra teksten.

En leser som kjenner referansen `John 3:16`, kan skrive den inn og sammenligne to oversettelser. En som bare husker uttrykket `love is patient`, kan søke i de lagrede versene, finne `1 Corinthians 13:4` og lese det i begge utgavene. Jeg valgte å kombinere API-oppslag med en lokal SQLite-database slik at leseren både kan slå opp referanser på nettet og bruke den lagrede samlingen uten nett.

## Project Overview

Start appen med `python main.py` fra prosjektmappen. Menyen er på engelsk. Valg 1–4 henter tekst fra nettet. Valg 5–9 bruker den lokale SQLite-databasen og kan brukes uten nett når Python-pakkene er installert.

| Valg | Hva leseren kan gjøre | Eksempel eller resultat |
|---|---|---|
| 1 | Velge fra åtte forslag om kjærlighet, tro og håp | Skriv `1` i listen for å lese `John 3:16`. |
| 2 | Slå opp en engelsk bibelreferanse | `John 3:16-17` gir to vers med hver sin overskrift. |
| 3 | Trekke et tilfeldig vers | Ett av de åtte forslagene åpnes i World English Bible (WEB). |
| 4 | Sammenligne samme vers i to engelske utgaver | Først vises WEB, deretter en tilgjengelig utgave fra API.Bible. |
| 5 | Bla etter tema i de lagrede versene | Velg tema og vers. Skriv `y` for å lagre en favoritt. |
| 6 | Åpne eller fjerne en favoritt | Favoritten finnes igjen neste gang appen starter. |
| 7 | Søke etter ord eller uttrykk i lagret tekst | `hope` gir fire referanser i startdatabasen. Trefflisten viser hvilke utgaver som inneholder uttrykket. |
| 8 | Lese de lagrede versene fra ett kapittel | Velg `John` og kapittel 3 for å lese vers 14–18 i begge utgavene. |
| 9 | Gjette referansen i en quiz | Én verstekst, tre ulike svaralternativer og fasit etter svaret. |
| 0 | Avslutte | Programmet returnerer til terminalen. |

**Slik henger koden sammen**

| Modul | Ansvar |
|---|---|
| `main.py` | Meny, tastaturvalg, de åtte forslagene og rekkefølgen på nettoppslagene. |
| `api_base.py` | Den abstrakte klassen `ApiBase` deler HTTP- og JSON-koden mellom klientene. |
| `bible_api.py` | `BibleApi` gjør en skrevet bibelreferanse om til en liste med vers. |
| `api_bible.py` | `BibleCatalogApi` finner tilgjengelige utgaver. `BibleVerseApi` henter teksten for en bestemt kombinasjon av vers og utgave. |
| `models.py` | Tre dataklasser beskriver dataene som menyen får tilbake: `BibleVerse`, `BibleTranslation` og `TranslatedVerse`. |
| `databasemeny.py` og `database.py` | Lokale søk, kapittelvisning, quiz og favoritter. Databasen kan bygges fra de seks CSV-filene og `skjema.sql`. |
| `hent_data.py` og `analyser_data.py` | Separate programmer for å oppdatere lagrede tekster fra API-et og analysere dem med Pandas og Matplotlib. |

Klientene arver den konkrete metoden `getrequest()` og implementerer den abstrakte metoden `getresults()` for hvert svarformat. Basisklassen beholder også skrivemåtene `get_request()` og `get_results()` som brukes i den opprinnelige koden. Dataklassene gir feltene navn. For eksempel beregner `BibleVerse.__post_init__()` referansen `John 3:16` fra boknavn, kapittel og versnummer.

## Description of APIs Used

| Tjeneste | Rolle | Tilgang |
|---|---|---|
| bible-api.com | Tolker leserens referanse og returnerer ett eller flere vers. Menyen bruker WEB. Importprogrammet kan hente både WEB og King James Version (KJV). | Offentlig GET-oppslag uten nøkkel. [Dokumentasjon](https://bible-api.com/) |
| API.Bible | Leverer listen over engelske utgaver som kontoen kan lese, og teksten i den valgte utgaven. | Begge oppslagene krever en nøkkel i HTTP-headeren `api-key`. [Dokumentasjon](https://docs.api.bible/) |

Ved menyvalg 4 gjør appen **tre oppslag**. For `John 3:16` gir det første oppslaget bokkoden `JHN`, kapittel `3` og vers `16`. Appen setter disse sammen til `JHN.3.16`. Det andre oppslaget henter katalogen fra API.Bible. Appen ser etter et utgavenavn som inneholder «King James», deretter «American Standard» og til slutt «Darby». Det tredje oppslaget bruker både utgave-ID-en fra katalogen og vers-ID-en fra det første svaret. Slik finner programmet samme bibelsted hos to forskjellige tjenester.

## API Key Acquisition Instructions

Du trenger en nøkkel for menyvalg 4. De andre valgene kan prøves med en gang utviklingsmiljøet er satt opp.

1. Opprett en konto hos API.Bible og fyll inn opplysningene om prosjektet. Velg en plan som dekker bruken. Starter-planen har en oppgitt grense på 5 000 kall per måned. En vellykket sammenligning bruker to av disse kallene. [Registrering](https://docs.api.bible/quick-start/create-your-account/) · [Kvoter](https://docs.api.bible/quick-start/rate-limiting/)
2. Logg inn og åpne **API Product → Dashboard**. Kopier din egen API-nøkkel fra dashbordet. [Slik finner du nøkkelen](https://docs.api.bible/quick-start/authentication/)
3. Lag en kopi av `.env.example` som heter `.env`, i samme mappe som `main.py`. På Mac kan du bruke `cp .env.example .env`. På Windows PowerShell kan du bruke `Copy-Item .env.example .env`. Har du allerede en `.env`, åpner du den eksisterende filen.
4. Skriv nøkkelen etter likhetstegnet, lagre filen og start appen på nytt.

   ```dotenv
   API_BIBLE_KEY=din_egen_nokkel
   ```

5. Prøv menyvalg `4` med `John 3:16`. Når nøkkelen gir tilgang til en støttet utgave, vises begge tekstene. Oppbevar den utfylte `.env` lokalt. Prosjektets `.gitignore` utelater filen fra Git. Utelat den også når du lager en ZIP manuelt.

## API Parameters Documentation

Alle oppslag bruker HTTP GET. En stiparameter identifiserer ressursen. En spørringsparameter følger etter `?` i adressen og styrer blant annet språk og tekstformat.

| Endepunkt | Parameter | Krav og bruk i appen |
|---|---|---|
| `https://bible-api.com/{reference}` | `reference` i stien | Påkrevd. Et mellomrom i `John 3:16` blir til `%20`. For et intervall kan leseren skrive `John 3:16-17`. |
| Samme | `translation` i spørringen | Valgfri hos leverandøren. Appen sender `web` for vanlige oppslag. Den separate importen bruker også `kjv`. |
| `https://rest.api.bible/v1/bibles` | `language` i spørringen | Valgfri. `eng` filtrerer katalogen til engelske utgaver. |
| `https://rest.api.bible/v1/bibles/{bibleId}/verses/{verseId}` | `bibleId` og `verseId` i stien | Begge er påkrevd. Bruk utgavens faktiske katalog-ID og en vers-ID som `JHN.3.16`. |
| Samme versendepunkt | `content-type` i spørringen | Valgfri. Verdien `text` gir ren verstekst i JSON-feltet `content`. |
| Samme versendepunkt | `include-notes`, `include-titles`, `include-chapter-numbers`, `include-verse-numbers` | Valgfrie spørringsparametere. Appen setter alle fire til `false` og skriver selv referansen over verset. |
| Begge API.Bible-endepunktene | `api-key` i headeren | Påkrevd. Koden leser verdien fra `API_BIBLE_KEY` og sender den i forespørselen. |

Leverandørenes parameteroversikter: [referanser og oversettelser](https://bible-api.com/) · [katalogoppslag](https://docs.api.bible/guides/bibles/) · [oppslag på ett vers](https://docs.api.bible/guides/verses/).

## API Response Format Documentation

Følgende JSON-eksempler viser feltene appen leser. Verstekstene er forkortet. `<utgave-id>` står for ID-en som følger med det faktiske katalogsvaret.

**1. Referanseoppslag hos bible-api.com.** Feltet `verses` er en liste, også når det bare finnes ett vers i svaret. For hver rad lager klienten et `BibleVerse` med bok, kapittel, versnummer, tekst og oversettelsesnavn.

```json
{
  "translation_name": "World English Bible",
  "verses": [
    {"book_id": "JHN", "book_name": "John", "chapter": 3, "verse": 16, "text": "For God so loved the world, …"}
  ]
}
```

**2. Katalogsvar fra API.Bible.** Her er `data` en liste. Feltene `id` og `name` blir en `BibleTranslation`. Appen velger utgave etter navnet og sender tilhørende ID i neste forespørsel.

```json
{"data": [{"id": "<utgave-id>", "name": "King James Version"}]}
```

**3. Verssvar fra API.Bible.** Her er `data` ett objekt. `content` blir til `TranslatedVerse.text`. Appen henter utgavenavnet fra katalogen og viser `copyright` hvis det finnes. Hvis `reference` mangler, brukes den forespurte vers-ID-en som etikett.

```json
{"data": {"reference": "John 3:16", "content": "For God so loved the world, …", "copyright": "…"}}
```

[Prøv et faktisk oppslag for John 3:16](https://bible-api.com/john%203:16) · [API.Bibles katalogformat](https://docs.api.bible/guides/bibles/) · [API.Bibles versformat](https://docs.api.bible/guides/verses/).

## Virtual Environment Setup

Pakk ut prosjektet og åpne mappen **Bibelapp** i VS Code. Du skal se `main.py` og `requirements.txt` i samme mappe. Åpne **Terminal → New Terminal**. Bruk Python 3.10 eller nyere. Et virtuelt miljø gir prosjektet egne pakker, slik at de enkelt kan installeres på nytt på en annen maskin.

**Mac og Linux**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -3 --version
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Har du allerede laget miljøet, holder det å aktivere det. Bruker du Python-utvidelsen i VS Code, velg **Python: Select Interpreter** og tolken i `.venv`. Kommandoene i resten av dokumentet bruker `python` fra dette miljøet. Du kan også erstatte `python` med `./.venv/bin/python` på Mac eller `.\.venv\Scripts\python.exe` på Windows, for eksempel hvis PowerShell blokkerer aktivering.

## Dependency Installation

```bash
python -m pip install -r requirements.txt
python -m pip check
python -c "import requests, dotenv, pandas, matplotlib, sqlite3; print('OK')"
```

`requests` henter JSON over HTTPS. `python-dotenv` leser den lokale nøkkelen. Pandas og Matplotlib brukes av analyseprogrammet. SQLite følger med Pythons `sqlite3`-modul. Den siste kommandoen skal skrive `OK`.

## Application Execution Instructions

**Start hovedmenyen**

```bash
python main.py
```

En kort prøverunde fra menyen:

1. Velg `7`, skriv `love is patient` og velg treffet for `1 Corinthians 13:4`. Begge lagrede oversettelser åpnes. Skriv `y` for å lagre verset. Velg deretter `6` for å åpne favoritten igjen. Denne runden fungerer uten API-nøkkel.
2. Velg `2` og skriv `John 3:16`. Med nettforbindelse vises overskriften `John 3:16 - World English Bible`, fulgt av teksten og kilden. Prøv samme referanse i valg `4` for å kontrollere den andre tjenesten og din egen nøkkel.
3. Trykk Enter når programmet ber deg gå tilbake. Velg `0` for å avslutte.

**Database og tilhørende analyseprogrammer**

| Kommando fra prosjektmappen | Resultat |
|---|---|
| `python database.py` | Viser SQLite-versjonen og radtallene. Startdatabasen har 40 referanser, 80 verstekster og 0 favoritter. |
| `python hent_data.py` | Henter WEB og KJV på nytt for de åtte opprinnelige versene og oppdaterer 16 tekster i én transaksjon. |
| `python analyser_data.py` | Leser fra SQLite uten nett og lager `ordantall.png`. De åtte versene i startdataene gir 156 ord i WEB og 158 i KJV. |
| `python analyser_data.py --alle` | Analyserer alle 40 referansene og lagrer `ordantall_alle.png`. `--alle` kan også brukes ved ny API-import. |

Med SQLite-kommandolinjeverktøyet på Mac kan du også kjøre `sqlite3 -readonly -header -column bibelapp.db < sql/02_ytre_join.sql` for å se antall vers per tema. [SQL-eksempler](sql/) · [Relasjonsdiagram](dokumentasjon/relasjoner.png).

## Error Handling and Limitations

| Hva skjer? | Hva koden gjør og hva du kan prøve |
|---|---|
| `ModuleNotFoundError` ved oppstart | Kjør `python -c "import sys; print(sys.executable)"`. Kontroller at banen peker til prosjektets `.venv`, og installer deretter fra `requirements.txt` med samme tolk. |
| Et API er utilgjengelig, eller referansen finnes ikke | Forespørselen har et tidsavbrudd på 15 sekunder. HTTP-feil og nettverksfeil fanges i menyen. Prøv `John 3:16` for å kontrollere en kjent referanse, eller velg `5` for å lese lokalt. |
| Tjenesten svarer med ugyldig JSON eller uten verstekst | API-klientene validerer svaret. Menyen viser feilen og lar brukeren velge på nytt. |
| Valg 4 viser bare WEB | Les meldingen etter verset. Sjekk at du oppga ett enkelt vers, at `.env` ligger ved siden av `main.py`, og at kontoen har tilgang til en av utgavene appen ser etter. Start programmet på nytt etter endring av nøkkelen. |
| Det kommer en kvotefeil eller HTTP 429 | Vent før du prøver igjen. bible-api.com oppgir 15 forespørsler per 30 sekunder per IP-adresse. Importprogrammet har en pause mellom kallene. API.Bible har egne plankvoter. [bible-api.com](https://bible-api.com/) · [API.Bible-kvoter](https://docs.api.bible/quick-start/rate-limiting/) |
| Et ord eller kapittel mangler i det lokale biblioteket | Lokale søk omfatter de 80 medfølgende tekstene. Hvis du kjenner den engelske referansen, kan du bruke menyvalg 2 for et oppslag på nettet. |

Lokale favoritter er en styrke når appen brukes uten nett. De tilhører én databasefil, så flere lesere som deler filen deler også favorittliste. Menyvalg 4 sammenligner enkeltvers og forutsetter at bokkode, kapittel og versnummer svarer til det samme stedet i begge utgaver.

## Future Improvements and Enhancements

| Prioritet | Endring | Hvordan og hvorfor |
|---|---|---|
| 1 | La leseren velge sammenligningsutgave | Gjenbruk katalogsvaret i menyvalg 4. Vis navnene i en nummerert liste og behold tilhørende ID. Da kan leseren velge blant utgavene egen konto gir tilgang til. |
| 2 | Gjenbruke katalogen mens appen kjører | Lagre et vellykket katalogsvar i minnet og tilby oppfriskning dersom en utgave blir utilgjengelig. Gjentatte sammenligninger vil da kreve færre nettkall. |
| 3 | Sammenligne et kort versintervall | Utvid først til intervaller i ett kapittel. Koble tekstene på bok, kapittel og versnummer, og marker vers som bare én av utgavene returnerer. |

## Documentation Quality

Når menyen eller API-klientene endres, kan dokumentasjonen kontrolleres med to oppslag: `John 3:16` i valg 4 viser om vers-ID og utgave-ID overføres riktig, og `love is patient` i valg 7 viser om lagret tekst kan finnes og åpnes i begge lokale utgaver. Tabellene over beskriver startdatabasen som følger med denne versjonen. [Kilder til tekstene og utvalget](data/Kilder.md) · [Databaseskjema](skjema.sql).

**Bruk av KI.** Prosjektet bygger på den opprinnelige bibelappen. ChatGPT har bidratt til tilpasningen av dataklassene og den abstrakte API-klassen, SQLite-utvidelsen, menyvalg 5–9, analyseprogrammene og utformingen av denne README-en. Verstekstene kommer fra datakildene som er oppgitt i prosjektet.
