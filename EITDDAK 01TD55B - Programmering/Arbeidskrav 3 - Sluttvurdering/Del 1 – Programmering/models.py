"""Dataklasser for bibelvers og oversettelser fra de to API-ene."""

from dataclasses import dataclass, field


@dataclass
class BibleVerse:
    """Et vers fra bible-api.com med lesbar referanse."""

    book_id: str
    book_name: str
    chapter: int
    verse: int
    text: str
    translation: str
    reference: str = field(init=False)

    def __post_init__(self) -> None:
        self.reference = f"{self.book_name} {self.chapter}:{self.verse}"


@dataclass
class BibleTranslation:
    """En oversettelse fra katalogen til API.Bible."""

    id: str
    name: str


@dataclass
class TranslatedVerse:
    """Et vers i valgt oversettelse, med eventuell rettighetstekst."""

    reference: str
    text: str
    translation: str
    copyright: str = ""
