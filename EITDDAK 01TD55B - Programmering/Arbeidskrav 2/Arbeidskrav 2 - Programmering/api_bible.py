from urllib.parse import quote
from api_base import ApiBase
from models import BibleTranslation, TranslatedVerse


API_BIBLE_URL = "https://rest.api.bible/v1"


class BibleCatalogApi(ApiBase):
    def __init__(self, api_key):
        api_key = api_key.strip()

        if api_key == "":
            raise ValueError("Du må oppgi en API-nøkkel for API.Bible.")

        url = API_BIBLE_URL + "/bibles"
        params = {"language": "eng"}
        headers = {"api-key": api_key}

        super().__init__(url, params=params, headers=headers)

    # Henter en liste med tilgjengelige engelske bibeloversettelser.
    def get_results(self):
        data = self.get_request()
        records = data.get("data")

        if not isinstance(records, list):
            raise ValueError("Listen med bibeloversettelser har et ugyldig format.")

        translations = []

        for record in records:
            if not isinstance(record, dict):
                raise ValueError("En bibeloversettelse har et ugyldig format.")

            bible_id = record.get("id")
            name = record.get("name")

            if not isinstance(bible_id, str):
                raise ValueError("En bibeloversettelse mangler en gyldig ID.")

            if bible_id.strip() == "":
                raise ValueError("En bibeloversettelse mangler en ID.")

            if not isinstance(name, str):
                raise ValueError("En bibeloversettelse mangler et gyldig navn.")

            if name.strip() == "":
                raise ValueError("En bibeloversettelse mangler et navn.")

            bible_translation = BibleTranslation(
                id=bible_id,
                name=name,
            )

            translations.append(bible_translation)

        return translations

    # Returnerer den første oversettelsen fra listen.
    def get_result(self):
        translations = self.get_results()

        if len(translations) == 0:
            raise ValueError("Ingen engelske oversettelser er tilgjengelige med denne API-nøkkelen.")

        first_translation = translations[0]

        return first_translation


class BibleVerseApi(ApiBase):
    def __init__(self, bible_id, verse_id, api_key, translation_name):
        api_key = api_key.strip()

        if api_key == "":
            raise ValueError("Du må oppgi en API-nøkkel for API.Bible.")

        self.verse_id = verse_id
        self.translation_name = translation_name

        encoded_bible_id = quote(bible_id, safe="")
        encoded_verse_id = quote(verse_id, safe=".")

        url = API_BIBLE_URL + "/bibles/" + encoded_bible_id
        url = url + "/verses/" + encoded_verse_id

        params = {
            "content-type": "text",
            "include-notes": "false",
            "include-titles": "false",
            "include-chapter-numbers": "false",
            "include-verse-numbers": "false",
        }

        headers = {"api-key": api_key}

        super().__init__(url, params=params, headers=headers)

    # Henter ett bibelvers i den valgte oversettelsen.
    def get_result(self):
        data = self.get_request()
        record = data.get("data")

        if not isinstance(record, dict):
            raise ValueError("Det oversatte bibelverset har et ugyldig format.")

        text = record.get("content")

        if not isinstance(text, str):
            raise ValueError("Det oversatte bibelverset mangler tekst.")

        text = text.strip()

        if text == "":
            raise ValueError("Det oversatte bibelverset mangler tekst.")

        reference = record.get("reference")

        if not reference:
            reference = self.verse_id

        copyright_text = record.get("copyright")

        if not copyright_text:
            copyright_text = ""

        translated_verse = TranslatedVerse(
            reference=reference,
            text=text,
            translation=self.translation_name,
            copyright=copyright_text,
        )

        return translated_verse

    # Returnerer en liste som inneholder ett vers.
    def get_results(self):
        translated_verse = self.get_result()

        verses = []
        verses.append(translated_verse)

        return verses