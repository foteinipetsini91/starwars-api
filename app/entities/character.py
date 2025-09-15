
from sqlmodel import Field, Relationship, SQLModel
from app.entities.joinings import CharacterFilmJoin, CharacterStarshipJoin
from pydantic import validator

# Character model class. 
# Many to many relationship with film and starship
# The join tables between each entity are defined in joinings.py

class Character(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    height: str | None = Field(default=None)
    mass: str | None = Field(default=None)
    hair_color: str | None = Field(default=None)
    skin_color: str | None = Field(default=None)
    eye_color: str | None = Field(default=None)
    birth_year: str | None = Field(default=None)
    gender: str | None = Field(default=None)
    votes: int = Field(default=0, ge=0)
    films: list["Film"] = Relationship(back_populates="characters", link_model=CharacterFilmJoin)
    starships: list["Starship"]= Relationship(back_populates="characters", link_model=CharacterStarshipJoin)

    @validator("height", "mass")
    def postitive_fields(cls, value):
        if value is None:
            return value
        try:
            v = int(value) 
        except ValueError:
            raise ValueError("height/mass must be numeric strings")
        if v <= 0:
            raise ValueError("height/mass must be positive numbers")
        return value