"""Opprett SQLite-databasen fra de medfølgende CSV-filene ved første oppstart."""

import csv
import sqlite3
from contextlib import closing
from pathlib import Path

MAPPE = Path(__file__).resolve().parent
DATABASE = MAPPE / "bibelapp.db"
DATA = MAPPE / "data"
SKJEMA = MAPPE / "skjema.sql"
APP_ID = 1112097356
VERSJON = 1

# Foreldretabeller må legges inn før radene som peker til dem.
KOLONNER = {
    "tema": ("tema_id", "navn"),
    "boker": ("bok_id", "navn"),
    "vers": ("referanse", "bok_id", "kapittel", "nummer", "tema_id",
             "beskrivelse", "i_analyse"),
    "oversettelser": ("kode", "navn"),
    "verstekster": ("referanse", "oversettelseskode", "tekst"),
    "favoritter": ("referanse", "opprettet"),
}


def open_db(db_path: Path = DATABASE) -> sqlite3.Connection:
    """Åpne databasen med navngitte kolonner og aktive fremmednøkler."""
    db = sqlite3.connect(db_path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def les_csv(db: sqlite3.Connection, tabell: str) -> None:
    """Les én tabell. SQLite kontrollerer nøkler og verdier under import."""
    kolonner = KOLONNER[tabell]
    sql = (f"INSERT INTO {tabell} ({', '.join(kolonner)}) "
           f"VALUES ({', '.join('?' for _ in kolonner)})")
    with (DATA / f"{tabell}.csv").open(encoding="utf-8-sig", newline="") as fil:
        leser = csv.reader(fil, strict=True)
        if next(leser, None) != list(kolonner):
            raise ValueError(f"Feil kolonneoverskrifter i {tabell}.csv.")
        try:
            db.executemany(sql, leser)
        except (csv.Error, sqlite3.Error) as feil:
            raise ValueError(f"{tabell}.csv, linje {leser.line_num}: {feil}") from feil


def initialiser(db_path: Path = DATABASE) -> None:
    """Bygg skjema og importer CSV én gang, i en samlet transaksjon."""
    with closing(open_db(db_path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        tabeller = {
            rad[0] for rad in db.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' "
                "AND name NOT GLOB 'sqlite_*'"
            )
        }
        app_id = db.execute("PRAGMA application_id").fetchone()[0]
        versjon = db.execute("PRAGMA user_version").fetchone()[0]
        if tabeller or app_id or versjon:
            if app_id != APP_ID or versjon != VERSJON or not KOLONNER.keys() <= tabeller:
                raise ValueError("Ukjent eller ufullstendig databaseskjema i " + str(db_path))
            return

        # execute() beholder samme transaksjon for både skjema og CSV-innlasting.
        sql = ""
        for linje in SKJEMA.read_text(encoding="utf-8").splitlines(keepends=True):
            sql += linje
            if sqlite3.complete_statement(sql):
                db.execute(sql)
                sql = ""
        for tabell in KOLONNER:
            les_csv(db, tabell)


if __name__ == "__main__":
    try:
        initialiser()
        with closing(open_db()) as db:
            print(f"SQLite {sqlite3.sqlite_version} – {DATABASE.name}")
            for tabell in KOLONNER:
                antall = db.execute(f"SELECT COUNT(*) FROM {tabell}").fetchone()[0]
                print(f"{tabell}: {antall}")
    except (OSError, ValueError, csv.Error, sqlite3.Error) as feil:
        raise SystemExit(f"Kunne ikke åpne bibeldatabasen: {feil}")
