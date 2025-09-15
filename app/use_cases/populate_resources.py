from typing import Any
from app.repositories.Irepository import IRepository
from app.use_cases.Iusecase import IUseCase
from app.entities.joinings import FilmStarshipJoin, CharacterFilmJoin, CharacterStarshipJoin


class PopulateResources(IUseCase):
    
    def __init__(self, external_data_source: Any, repo: IRepository):
        self.external_data_source = external_data_source()
        self.repo = repo
        self.url_to_id_map = {"chars":{}, "films": {}, "starships": {}}

    def trigger_usecase(self):
        try:

            char_count, film_count, starship_count = self._insert_entities_in_db()
            self._insert_joining_entitites_in_db()

        except Exception as e:
            print(f"Error in trigger_usecase: {e}")
            raise
        return {
                "characters":char_count,
                "films":film_count,
                "starships":starship_count
            }
        

    def _insert_entities_in_db(self):
        char_count = 0
        film_count = 0
        starship_count = 0
        #we insert characters in chunks
        for chunk, urls, _, _ in self.external_data_source.feed_characters_entity():
            inserted_recs = self.repo.bulk_add(chunk)
            char_count += len(inserted_recs)
            for inserted_rec, url in zip(inserted_recs, urls):
                self.url_to_id_map["chars"][url] = inserted_rec.id

        #we insert the films in chunks
        for chunk, urls, _, _ in self.external_data_source.feed_films_entity():
            inserted_recs = self.repo.bulk_add(chunk)
            film_count += len(inserted_recs)
            for inserted_rec, url in zip(inserted_recs, urls):
                self.url_to_id_map["films"][url] = inserted_rec.id

        #we insert the starship in chunks
        for chunk, urls, _, _ in self.external_data_source.feed_starship_entity():
            inserted_recs = self.repo.bulk_add(chunk)
            starship_count += len(inserted_recs)
            for inserted_rec, url in zip(inserted_recs, urls):
                self.url_to_id_map["starships"][url] = inserted_rec.id
        return char_count, film_count, starship_count

    def _insert_joining_entitites_in_db(self):
        for _, _, films_urls, starship_urls in self.external_data_source.feed_characters_entity():
            
            char_film_join = [
                CharacterFilmJoin(
                    character_id=self.url_to_id_map["chars"][char_url],
                    film_id=self.url_to_id_map["films"][film_url],
                )
                for char_url, film_url in films_urls
            ]
            char_starship_join = [
                CharacterStarshipJoin(
                    character_id=self.url_to_id_map["chars"][char_url],
                    starship_id=self.url_to_id_map["starships"][starship_url],
                )
                for char_url, starship_url in starship_urls
            ]
            self.repo.bulk_add(char_film_join+char_starship_join)

        for _, _, _, films_starship_urls in self.external_data_source.feed_films_entity():
            
            film_starship_join = [
                FilmStarshipJoin(
                    film_id=self.url_to_id_map["films"][film_url],
                    starship_id=self.url_to_id_map["starships"][starship_url],
                )
                for film_url, starship_url in films_starship_urls
            ]
            self.repo.bulk_add(film_starship_join)
