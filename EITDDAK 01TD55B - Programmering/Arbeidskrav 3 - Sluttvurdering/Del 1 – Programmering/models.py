# Følgende klasse skal vi bruke utover Arbeidskrav 2 og er sentralt for 
# arbeidskravet skal godkjennes. Har prøvd å gjøre det så ryddig som mulig 
# og ta med alle verdier som kan være relevant når vi henter inn data fra API
class BibleVerse:
    def __init__(self, book_id, book_name, chapter, verse, text, translation):
        self.book_id = book_id
        self.book_name = book_name
        self.chapter = chapter
        self.verse = verse
        self.text = text
        self.translation = translation
        self.reference = f"{self.book_name} {self.chapter}:{self.verse}"

# Denne klassen bruker vi for oversettelse av bibbel vers. 
class BibleTranslation:

    def __init__(self, id, name):
        self.id = id
        self.name = name

# Denne klassen henger med forrige, da dette vil brukes når vi har allerede 
# en oversettelse. 
class TranslatedVerse:

    def __init__(self, reference, text, translation, copyright=""):
        self.reference = reference
        self.text = text
        self.translation = translation
        self.copyright = copyright
