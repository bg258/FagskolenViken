import requests
from abc import ABC, abstractmethod

class ApiBase(ABC):
    def __init__(self, url: str, params=None, headers=None):
        self.url = url
        self.params = {} if params is None else params
        self.headers = {} if headers is None else headers

    def get_request(self) -> dict:
        # Vi henter JSON respons og hver sub-klasse vil da omgjøre til det relevante data klasse.""
        response = requests.get( self.url, params=self.params, headers=self.headers, timeout=15,)
        response.raise_for_status()

        try:
            data = response.json()
        except ValueError as error:
            raise ValueError("API-en kunne ikke returner en gyldig JSON respons.") from error

        if not isinstance(data, dict):
            raise ValueError("API-en returnerte en ugyldig format som ikke kan leses av programmet.")
        return data

    # abstrakt metode som tvinger alle klasser å ha følgende metode. 
    # Vi vil gjerne returne resultatene vi får inn som en liste med data objekter. 
    @abstractmethod
    def get_results(self) -> list:
        pass

    # følgende metode gjør det samme som den som ligger ovenfor, 
    # men kun returnerer en enkelt data objekt. vi kan også 
    # gjøre det slik at vi returnerer en error hvis resultat 
    # ikke eksisterer (rett og slett at vi ikke får noe tilbake)
    @abstractmethod
    def get_result(self):
        """Return one data object, or raise an error if no result exists."""
        pass
