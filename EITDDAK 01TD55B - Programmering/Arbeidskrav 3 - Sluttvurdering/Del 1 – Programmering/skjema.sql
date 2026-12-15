-- SQLite: slå på kontroll av fremmednøkler for hver tilkobling.
PRAGMA foreign_keys = ON;

CREATE TABLE tema (
    tema_id INTEGER PRIMARY KEY,
    navn TEXT NOT NULL UNIQUE CHECK (length(trim(navn)) > 0)
);

CREATE TABLE boker (
    bok_id TEXT PRIMARY KEY NOT NULL CHECK (length(trim(bok_id)) > 0),
    navn TEXT NOT NULL UNIQUE CHECK (length(trim(navn)) > 0)
);

CREATE TABLE vers (
    referanse TEXT PRIMARY KEY NOT NULL CHECK (length(trim(referanse)) > 0),
    bok_id TEXT NOT NULL REFERENCES boker(bok_id),
    kapittel INTEGER NOT NULL CHECK (typeof(kapittel) = 'integer' AND kapittel > 0),
    nummer INTEGER NOT NULL CHECK (typeof(nummer) = 'integer' AND nummer > 0),
    tema_id INTEGER NOT NULL REFERENCES tema(tema_id),
    beskrivelse TEXT NOT NULL CHECK (length(trim(beskrivelse)) > 0),
    i_analyse INTEGER NOT NULL CHECK (i_analyse IN (0, 1)),
    UNIQUE (bok_id, kapittel, nummer)
);

CREATE TABLE oversettelser (
    kode TEXT PRIMARY KEY NOT NULL CHECK (length(trim(kode)) > 0),
    navn TEXT NOT NULL CHECK (length(trim(navn)) > 0)
);

CREATE TABLE verstekster (
    referanse TEXT NOT NULL REFERENCES vers(referanse),
    oversettelseskode TEXT NOT NULL REFERENCES oversettelser(kode),
    tekst TEXT NOT NULL CHECK (length(trim(tekst)) > 0),
    PRIMARY KEY (referanse, oversettelseskode)
);

CREATE TABLE favoritter (
    referanse TEXT PRIMARY KEY NOT NULL REFERENCES vers(referanse),
    opprettet TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_vers_tema ON vers(tema_id);
CREATE INDEX idx_verstekster_utgave ON verstekster(oversettelseskode);

-- Signatur og skjemaversjon som programmet kjenner igjen ved oppstart.
PRAGMA application_id = 1112097356;
PRAGMA user_version = 1;
