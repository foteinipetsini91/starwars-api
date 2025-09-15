
from sqlmodel import Field, Relationship, Session, SQLModel
from sqlalchemy.orm import Mapped
from app.entities.joinings import CharacterFilmJoin, FilmStarshipJoin
from pydantic import validator

# Film model class. 
# Many to many relationship with character and starship
# The join tables between each entity are defined in joinings.py

class Film(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(index=True, unique=True)
    episode_id: int | None = Field(default=None, ge=0)
    opening_crawl: str | None = Field(default=None)
    director: str | None = Field(default=None)
    producer: str | None = Field(default=None)
    release_date: str | None = Field(default=None)
    votes: int = Field(default=0, ge=0)
    characters: list["Character"] = Relationship(back_populates="films", link_model=CharacterFilmJoin)
    starships: list["Starship"] = Relationship(back_populates="films", link_model=FilmStarshipJoin)

