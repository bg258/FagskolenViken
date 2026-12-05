from urllib.parse import quote
from api_base import ApiBase
from models import BibleVerse


class BibleApi(ApiBase):
    def __init__(self, reference, translation="web"):
        reference = reference.strip()

        if reference == "":
            raise ValueError("Enter a Bible reference, for example John 3:16.")

        encoded_reference = quote(reference, safe=":,-")
        url = "https://bible-api.com/" + encoded_reference
        params = {"translation": translation}

        super().__init__(url, params=params)

    def get_results(self):
        data = self.get_request()

        if data.get("error"):
            raise ValueError("Could not find that Bible reference. Try again.")
            raise ValueError("Vi kunne dessverre ikke finne ingen bibel vers med den info du har oppgitt. Prøv igjen...")
        records = data.get("verses")

        if not isinstance(records, list):
            raise ValueError("Ingen bibel vers denne gangen...")

        if len(records) == 0:
            raise ValueError("Ingen bibel vers ble returnert. Beklager...!")

        translation = data.get("translation_name")

        if not translation:
            translation = self.params["translation"]

        verses = []

        for record in records:
            if not isinstance(record, dict):
                raise ValueError("Følgende bibel vers har en ugyldig format. Prøv igjen")

            text = record.get("text")

            if not isinstance(text, str):
                raise ValueError("Følgende bibel vers har ingen text. Prøv igjen.")

            text = text.strip()

            if text == "":
                raise ValueError("Følgende bibel vers har ingen text. Prøv igjen.")

            book_id = record["book_id"]
            book_name = record["book_name"]
            chapter = int(record["chapter"])
            verse_number = int(record["verse"])

            bible_verse = BibleVerse(
                book_id=book_id,
                book_name=book_name,
                chapter=chapter,
                verse=verse_number,
                text=text,
                translation=translation,
            )

            verses.append(bible_verse)

        return verses

    # Vi returnerer en liste med vers fra listen vaar"
    def get_result(self):
        verses = self.get_results()
        first_verse = verses[0]
        return first_verse