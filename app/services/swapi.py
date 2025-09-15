import requests
from app.entities.character import Character
from app.entities.film import Film
from app.entities.starship import Starship

SWAPI_BASE_URL = "https://swapi.info/api"
CHARACTERS_URL = f"{SWAPI_BASE_URL}/people"
FILMS_URL = f"{SWAPI_BASE_URL}/films"
STARSHIPS_URL = f"{SWAPI_BASE_URL}/starships"
BATCH_SIZE = 10

class Swapi():

    def _fetch_resources(self, url: str):
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    def _chunks(self, data):
        for i in range(0, len(data), BATCH_SIZE):
            yield data[i:i + BATCH_SIZE]


    def feed_characters_entity(self):
        data = self._fetch_resources(CHARACTERS_URL)        
        for chunk in self._chunks(data):
            characters_list, characters_urls, films_urls, starship_urls = [], [], [], []
            for character in chunk:
                characters_list.append(
                    Character(
                        name=character.get("name"),
                        height=character.get("height"),
                        mass=character.get("mass"),
                        hair_color=character.get("hair_color"),
                        skin_color=character.get("skin_color"),
                        eye_color=character.get("eye_color"),
                        birth_year=character.get("birth_year"),
                        gender=character.get("gender")
                    )
                )
                chat_url = character.get("url")
                characters_urls.append(chat_url)
                films_urls.extend([
                    (chat_url, film_url)
                    for film_url in character.get("films")
                ])
                starship_urls.extend([
                    (chat_url, starship_url)
                    for starship_url in character.get("starships")]
                    )
            yield characters_list, characters_urls, films_urls, starship_urls

    def feed_films_entity(self):
        data = self._fetch_resources(FILMS_URL)        
        for chunk in self._chunks(data):
            films_list, films_urls, chars_urls, starship_urls = [], [], [], []
            for film in chunk:
                films_list.append(
                    Film(
                        title=film.get("title"),
                        episode_id=film.get("episode_id"),
                        opening_crawl=film.get("opening_crawl"),
                        director=film.get("director"),
                        producer=film.get("producer"),
                        release_date=film.get("release_date")
                    )
                )
                film_url = film.get("url")
                films_urls.append(film_url)
                starship_urls.extend([
                    (film_url, starship_url)
                    for starship_url in film.get("starships")])
                chars_urls.extend(
                    [
                        (film_url, char_url)
                        for char_url in film.get("characters")
                    ])
            yield films_list, films_urls, chars_urls, starship_urls

    def feed_starship_entity(self):
        data = self._fetch_resources(STARSHIPS_URL)        
        for chunk in self._chunks(data):
            starship_list, starship_urls, films_urls, chars_urls = [], [], [], []
            for starship in chunk:
                starship_list.append(
                    Starship(
                        name=starship.get("name"),
                        model=starship.get("model"),
                        manufacturer=starship.get("manufacturer"),
                        cost_in_credits=starship.get("cost_in_credits"),
                        max_atmosphering_speed=starship.get("max_atmosphering_speed"),
                        crew=starship.get("crew"),
                        passengers=starship.get("passengers"),
                        cargo_capacity=starship.get("cargo_capacity"),
                        consumables=starship.get("consumables"),
                        hyperdrive_rating=starship.get("hyperdrive_rating"),
                        MGLT=starship.get("MGLT"),
                        starship_class=starship.get("starship_class")

                    )
                )
                starship_url = starship.get("url")
                starship_urls.append(starship_url)
                films_urls.extend([
                    (starship_url, film_url)
                    for film_url in starship.get("films")
                ])
                chars_urls.extend([
                    (starship_url, char_url)
                    for char_url in starship.get("pilots")
                ])
            yield starship_list, starship_urls, films_urls, chars_urls
