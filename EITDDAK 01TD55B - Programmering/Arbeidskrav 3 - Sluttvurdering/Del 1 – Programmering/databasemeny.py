"""Lokal lesing og favoritter i bibelappens SQLite-database."""

import csv
import random
import sqlite3
from contextlib import closing

from database import initialiser, open_db


def choose_row(rows, labels):
    """Let the reader choose one row from a numbered list."""
    for number, label in enumerate(labels, start=1):
        print(f"{number}. {label}")
    choice = input("Choose a number, or Enter to return: ").strip()
    if choice:
        try:
            number = int(choice)
            if 1 <= number <= len(rows):
                return rows[number - 1]
        except ValueError:
            pass
        print("Please choose a number from the list.")
    return None


def read_saved(db, reference):
    """Read local editions and allow one change to the favorites list."""
    texts = db.execute("""
        SELECT o.navn, t.tekst
        FROM verstekster AS t
        JOIN oversettelser AS o ON o.kode = t.oversettelseskode
        WHERE t.referanse = ?
        ORDER BY o.navn
    """, (reference,)).fetchall()
    print(f"\n{reference}")
    for edition, verse_text in texts:
        print(f"\n{edition}\n{' '.join(verse_text.split())}")
    if not texts:
        print("There is no saved text for this reference yet.")
    favorite = db.execute(
        "SELECT 1 FROM favoritter WHERE referanse = ?", (reference,)
    ).fetchone()
    if favorite:
        if input("Remove from favorites? [y/N] ").strip().lower() == "y":
            with db:
                db.execute("DELETE FROM favoritter WHERE referanse = ?", (reference,))
            print("Removed from favorites.")
    elif input("Save to favorites? [y/N] ").strip().lower() == "y":
        with db:
            db.execute("""
                INSERT INTO favoritter (referanse) VALUES (?)
                ON CONFLICT(referanse) DO NOTHING
            """, (reference,))
        print("Saved to favorites.")


def local_library(favorites=False):
    """Browse themes or favorites without a network connection."""
    initialiser()
    with closing(open_db()) as db:
        if favorites:
            rows = db.execute("""
                SELECT f.referanse, f.opprettet
                FROM favoritter AS f
                ORDER BY f.opprettet DESC, f.referanse
            """).fetchall()
            if not rows:
                print("No favorites yet. Open a verse in menu 5 to save it.")
                return
        else:
            themes = db.execute("SELECT tema_id, navn FROM tema ORDER BY navn").fetchall()
            if not themes:
                print("There are no themes in the library.")
                return
            theme = choose_row(themes, [name for _, name in themes])
            if theme is None:
                return
            rows = db.execute("""
                SELECT referanse, beskrivelse FROM vers
                WHERE tema_id = ? ORDER BY bok_id, kapittel, nummer
            """, (theme[0],)).fetchall()
            if not rows:
                print("There are no verses in this theme yet.")
                return
        selection = choose_row(rows, [f"{ref} — {detail}" for ref, detail in rows])
        if selection:
            read_saved(db, selection[0])


def search_text(db):
    """Find a word or phrase in the stored translations."""
    term = input("Search the verse texts (e.g. hope), or Enter to return: ").strip()
    if not term:
        return
    matches = db.execute("""
        SELECT t.referanse, t.oversettelseskode
        FROM verstekster AS t
        JOIN vers AS v ON v.referanse = t.referanse
        WHERE instr(lower(t.tekst), lower(?)) > 0
        ORDER BY v.bok_id, v.kapittel, v.nummer, t.oversettelseskode
    """, (term,))
    editions = {}
    for reference, code in matches:
        editions.setdefault(reference, []).append(code.upper())
    if not editions:
        print("No matching verses.")
        return
    labels = [f"{ref} — {', '.join(codes)}" for ref, codes in editions.items()]
    reference = choose_row(list(editions), labels)
    if reference:
        read_saved(db, reference)


def browse_chapter(db):
    """Read all locally stored verses in a book and chapter, in verse order."""
    books = db.execute("""
        SELECT DISTINCT b.bok_id, b.navn FROM boker AS b
        JOIN vers AS v ON v.bok_id = b.bok_id
        JOIN verstekster AS t ON t.referanse = v.referanse
        ORDER BY b.navn
    """).fetchall()
    if not books:
        print("There are no saved chapters yet.")
        return
    print("Choose a book:")
    book = choose_row(books, [row["navn"] for row in books])
    if book is None:
        return
    chapters = db.execute("""
        SELECT DISTINCT v.kapittel FROM vers AS v
        JOIN verstekster AS t ON t.referanse = v.referanse
        WHERE v.bok_id = ? ORDER BY v.kapittel
    """, (book["bok_id"],)).fetchall()
    print(f"Saved chapters in {book['navn']}:")
    chapter = choose_row(chapters, [f"Chapter {row['kapittel']}" for row in chapters])
    if chapter is None:
        return
    texts = db.execute("""
        SELECT v.referanse, t.oversettelseskode, t.tekst
        FROM vers AS v JOIN verstekster AS t ON t.referanse = v.referanse
        WHERE v.bok_id = ? AND v.kapittel = ?
        ORDER BY v.nummer, t.oversettelseskode
    """, (book["bok_id"], chapter["kapittel"]))
    last_reference = None
    for reference, edition, text in texts:
        if reference != last_reference:
            print(f"\n{reference}")
            last_reference = reference
        print(f"{edition.upper()}: {' '.join(text.split())}")


def verse_quiz(db):
    """Show a saved text and ask the reader which of three references it is."""
    rows = db.execute("""
        SELECT DISTINCT referanse FROM verstekster ORDER BY RANDOM() LIMIT 3
    """).fetchall()
    options = [row["referanse"] for row in rows]
    if len(options) < 3:
        print("The quiz needs texts for at least three different verses.")
        return
    correct = random.choice(options)
    edition, text = db.execute("""
        SELECT oversettelseskode, tekst FROM verstekster
        WHERE referanse = ? ORDER BY RANDOM() LIMIT 1
    """, (correct,)).fetchone()
    print(f"\nWhich verse is this? ({edition.upper()})")
    print(" ".join(text.split()))
    answer = choose_row(options, options)
    if answer == correct:
        print(f"Correct! The verse is {correct}.")
    elif answer is not None:
        print(f"The correct answer is {correct}.")


def vis_databasemeny(favoritter=False, *, valg=None):
    """Åpne biblioteket, og returner til hovedmenyen ved en databasefeil."""
    try:
        if valg is None:
            local_library(favorites=favoritter)
            return
        verktoy = {"7": search_text, "8": browse_chapter, "9": verse_quiz}
        initialiser()
        with closing(open_db()) as db:
            verktoy[valg](db)
    except (sqlite3.Error, csv.Error, OSError, ValueError) as feil:
        print("Could not open the local library:", feil)
