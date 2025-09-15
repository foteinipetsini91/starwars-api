from sqlmodel import Field, SQLModel

class CharacterFilmJoin(SQLModel, table=True):
    character_id: int | None = Field(default=None, foreign_key="character.id", primary_key=True)
    film_id: int | None = Field(default=None, foreign_key="film.id", primary_key=True)

class CharacterStarshipJoin(SQLModel, table=True):
    character_id: int | None = Field(default=None, foreign_key="character.id", primary_key=True)
    starship_id: int | None = Field(default=None, foreign_key="starship.id", primary_key=True)

class FilmStarshipJoin(SQLModel, table=True):
    film_id: int | None = Field(default=None, foreign_key="film.id", primary_key=True)
    starship_id: int | None = Field(default=None, foreign_key="starship.id", primary_key=True)

