"""Oppdater begge oversettelsene av analyseutvalget fra bible-api.com."""

import argparse
import csv
import sqlite3
import time
from contextlib import closing
from pathlib import Path

import requests

from bible_api import BibleApi
from database import DATABASE, initialiser, open_db


OVERSETTELSER = {"web": "World English Bible", "kjv": "King James Version"}


def hent_vers(database: Path = DATABASE, alle: bool = False) -> list[tuple[str, str, str]]:
    """Hent begge tekster for analyseutvalget, eller for alle valgte referanser."""
    with closing(open_db(database)) as db:
        referanser = db.execute(
            "SELECT referanse FROM vers WHERE i_analyse = 1 OR ? = 1 ORDER BY referanse",
            (int(alle),)
        ).fetchall()
    if not referanser:
        raise ValueError("Databasen mangler vers i analyseutvalget.")

    rader = []
    for (referanse,) in referanser:
        for kode, navn in OVERSETTELSER.items():
            if rader:
                time.sleep(2.1)
            print(f"Henter {referanse} ({kode.upper()}) …", flush=True)
            try:
                vers = BibleApi(referanse, kode).get_results()
                if len(vers) != 1 or vers[0].reference != referanse:
                    raise ValueError("Svaret inneholder ikke det forventede verset.")
                if vers[0].translation not in (navn, kode):
                    raise ValueError("Svaret inneholder en annen oversettelse.")
                rader.append((referanse, kode, vers[0].text))
            except (requests.RequestException, ValueError, KeyError, TypeError) as feil:
                raise ValueError(f"Kunne ikke hente {referanse} ({kode}): {feil}") from feil
    return rader


def lagre_vers(rader: list[tuple[str, str, str]], database: Path = DATABASE) -> None:
    """Skriv hele oppdateringen i én transaksjon etter vellykket henting."""
    with closing(open_db(database)) as db, db:
        db.executemany("""
            INSERT INTO verstekster (referanse, oversettelseskode, tekst)
            VALUES (?, ?, ?)
            ON CONFLICT(referanse, oversettelseskode)
            DO UPDATE SET tekst = excluded.tekst
        """, rader)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alle", action="store_true",
                        help="Oppdater begge utgavene for hele biblioteket.")
    args = parser.parse_args()
    try:
        initialiser()
        rader = hent_vers(alle=args.alle)
        lagre_vers(rader)
    except (ValueError, OSError, csv.Error, sqlite3.Error) as feil:
        raise SystemExit(f"Importen ble avbrutt: {feil}")
    print(f"Lagret {len(rader)} verstekster i {DATABASE.name}.")
