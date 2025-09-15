from sqlmodel import Field, Relationship, SQLModel
from app.entities.joinings import CharacterStarshipJoin, FilmStarshipJoin

# Starship model class. 
# Many to many relationship with film and character
# The join tables between each entity are defined in joinings.py

class Starship(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    model: str | None = Field(default=None)
    manufacturer: str | None = Field(default=None)
    cost_in_credits: str | None = Field(default=None)
    length: str | None = Field(default=None)
    max_atmosphering_speed: str | None = Field(default=None)
    crew: str | None = Field(default=None)
    passengers: str | None = Field(default=None)
    cargo_capacity: str | None = Field(default=None)
    consumables: str | None = Field(default=None)
    hyperdrive_rating: str | None = Field(default=None)
    MGLT: str | None = Field(default=None)
    starship_class: str | None = Field(default=None)
    votes: int = Field(default=0, ge=0)
    characters: list["Character"] = Relationship(back_populates="starships", link_model=CharacterStarshipJoin)
    films: list["Film"] = Relationship(back_populates="starships", link_model=FilmStarshipJoin)

