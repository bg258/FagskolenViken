# Kilder til verstekstene

Datasettet dekker 40 referanser fra åtte bøker i to engelske oversettelser, World English Bible (WEB) og King James Version (KJV). De fem versene fra hver bok er valgt rundt én av de åtte opprinnelige referansene i bibelappen. Dette er et tematisk utvalg.

- **Dataleverandør.** bible-api.com, drevet av Tim Morgan. API-et oppgir både WEB og KJV som «Public Domain». [API-beskrivelse og oversettelser](https://bible-api.com/)
- **Kildetekstene.** Leverandørens kildearkiv er seven1m/open-bibles. Denne utgaven av arkivet inneholder WEB i USFX og KJV i OSIS. [Arkiv og beskrivelse](https://github.com/seven1m/open-bibles/tree/3c3298f0e12b14f279c3080851e07745d8403d0a) · [WEB](https://raw.githubusercontent.com/seven1m/open-bibles/3c3298f0e12b14f279c3080851e07745d8403d0a/eng-web.usfx.xml) · [KJV](https://raw.githubusercontent.com/seven1m/open-bibles/3c3298f0e12b14f279c3080851e07745d8403d0a/eng-kjv.osis.xml)
- **Formatering.** Hver tekst gjelder ett vers. Linjeskift og gjentatte blanktegn er erstattet med ett mellomrom. Tekstfeltene inneholder ikke fotnoter, kapitteloverskrifter eller versnumre. Ordantall beregnes ved å dele teksten på blanktegn.

De åtte referansene i den opprinnelige appen gir 156 ord i WEB og 158 ord i KJV. Alle de 16 enkeltmålingene stemmer med resultatene fra studentens opprinnelige kjøring.

## Kontroll mot API-et

Alle 80 verstekster er også hentet i 16 svar direkte fra bible-api.com, ett oppslag per versintervall og oversettelse. Hver normalisert tekst ble sammenlignet tegn for tegn med kildearkivet. Alle 80 var like.

| Utvalg | WEB | KJV |
|---|---|---|
| John 3:14-18 | [API](https://bible-api.com/John%203:14-18?translation=web) | [API](https://bible-api.com/John%203:14-18?translation=kjv) |
| 1 Corinthians 13:2-6 | [API](https://bible-api.com/1%20Corinthians%2013:2-6?translation=web) | [API](https://bible-api.com/1%20Corinthians%2013:2-6?translation=kjv) |
| 1 John 4:6-10 | [API](https://bible-api.com/1%20John%204:6-10?translation=web) | [API](https://bible-api.com/1%20John%204:6-10?translation=kjv) |
| Hebrews 11:1-5 | [API](https://bible-api.com/Hebrews%2011:1-5?translation=web) | [API](https://bible-api.com/Hebrews%2011:1-5?translation=kjv) |
| Proverbs 3:3-7 | [API](https://bible-api.com/Proverbs%203:3-7?translation=web) | [API](https://bible-api.com/Proverbs%203:3-7?translation=kjv) |
| Mark 11:21-25 | [API](https://bible-api.com/Mark%2011:21-25?translation=web) | [API](https://bible-api.com/Mark%2011:21-25?translation=kjv) |
| Jeremiah 29:9-13 | [API](https://bible-api.com/Jeremiah%2029:9-13?translation=web) | [API](https://bible-api.com/Jeremiah%2029:9-13?translation=kjv) |
| Romans 15:11-15 | [API](https://bible-api.com/Romans%2015:11-15?translation=web) | [API](https://bible-api.com/Romans%2015:11-15?translation=kjv) |
