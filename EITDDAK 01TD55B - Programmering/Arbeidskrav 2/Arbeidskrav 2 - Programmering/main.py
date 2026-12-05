"""A terminal app for reading Bible verses and comparing translations."""

import os
import random
from pathlib import Path

import requests
from dotenv import load_dotenv

from api_bible import BibleCatalogApi, BibleVerseApi
from bible_api import BibleApi
from models import BibleVerse, TranslatedVerse


VERSES = [
    ("John 3:16", "Love", "God's love for the world"),
    ("1 Corinthians 13:4", "Love", "Love is patient"),
    ("1 John 4:8", "Love", "God is love"),
    ("Hebrews 11:1", "Faith", "The meaning of faith"),
    ("Proverbs 3:5", "Faith", "Trust in the Lord"),
    ("Mark 11:24", "Faith", "Faith and prayer"),
    ("Jeremiah 29:11", "Hope", "A future and a hope"),
    ("Romans 15:13", "Hope", "Joy, peace, and hope"),
]


def verse_retrieval(reference: str) -> list[BibleVerse]:
    return BibleApi(reference).get_results()


def compare_bible(verse: BibleVerse, api_key: str) -> TranslatedVerse:
    translations = BibleCatalogApi(api_key).get_results()
    preferred_names = ["king james", "american standard", "darby"]

    bible = None
    for name in preferred_names:
        for translation in translations:
            if name in translation.name.lower():
                bible = translation
                break
        if bible is not None:
            break

    if bible is None:
        raise ValueError(
            "No King James, American Standard or Darby translation is available "
            "for this API key. Check your API.Bible access."
        )

    verse_id = f"{verse.book_id.upper()}.{verse.chapter}.{verse.verse}"
    api = BibleVerseApi(bible.id, verse_id, api_key, bible.name)
    return api.get_result()


def read_verse(reference: str, compare: bool = False, api_key: str = ""):
    try:
        verses = verse_retrieval(reference)
        for verse in verses:
            print(f"\n{verse.reference} - {verse.translation}")
            print("-" * 45)
            print(" ".join(verse.text.split()))
        print("\nSource: bible-api.com - https://bible-api.com/")
    except (requests.RequestException, ValueError, KeyError, TypeError) as error:
        print("Sorry, could not get the verse:", error)
        return

    if not compare:
        return
    if not api_key.strip():
        print("Add your own API_BIBLE_KEY to a local .env file to compare translations.")
        return
    if len(verses) != 1:
        print("Please compare one verse at a time.")
        return

    try:
        translated_verse = compare_bible(verses[0], api_key)
        print(f"\n{translated_verse.reference} - {translated_verse.translation}")
        print("-" * 45)
        print(" ".join(translated_verse.text.split()))
        if translated_verse.copyright:
            print(" ".join(translated_verse.copyright.split()))
        print("Source: API.Bible - https://api.bible/")
    except (requests.RequestException, ValueError, KeyError, TypeError) as error:
        print("Sorry, could not compare the translations:", error)


def choose_verse(bible_verses):
    print("\nHere is a list of suggested Bible verses:")
    for number, (reference, topic, description) in enumerate(bible_verses, start=1):
        print(f"{number}. {reference} - {topic} - {description}")

    chosen_verse = input("Choose a number, or press Enter to go back: ").strip()
    if chosen_verse == "":
        return

    try:
        number = int(chosen_verse)
    except ValueError:
        print("Please enter a whole number from the list.")
        return

    if 1 <= number <= len(bible_verses):
        read_verse(bible_verses[number - 1][0])
    else:
        print("Please choose a number from the list.")


def main():
    load_dotenv(dotenv_path=Path(__file__).with_name(".env"))
    api_key = os.getenv("API_BIBLE_KEY", "").strip()

    while True:
        print("\n========== Bible Verses ==========")
        print("1 Browse suggested Bible verses")
        print("2 Search by Bible reference")
        print("3 Random verse from the suggestions")
        print("4 Compare translations (English)")
        print("0 Exit")

        choice = input("\nChoose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            choose_verse(VERSES)
        elif choice == "2":
            reference = input("Enter a reference (e.g. John 3:16): ").strip()
            if reference:
                read_verse(reference)
        elif choice == "3":
            reference, topic, description = random.choice(VERSES)
            print("Random verse:", reference)
            read_verse(reference)
        elif choice == "4":
            reference = input("Verse to compare (e.g. John 3:16): ").strip()
            if reference:
                read_verse(reference, compare=True, api_key=api_key)
        else:
            print("Invalid choice. Choose a number from 0 to 4.")

        input("--- Press Enter to return to the menu ... ")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
