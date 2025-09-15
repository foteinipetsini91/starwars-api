from enum import Enum
from app.entities.character import Character
from app.entities.film import Film
from app.entities.starship import Starship

class ResourceName(str, Enum):
    characters = "characters"
    films = "films"
    starships = "starships"

class ResourceMapping:
    resource_mapping = {
        "characters": Character,
        "films": Film,
        "starships": Starship
    }