from sqlmodel import SQLModel, Field
from pydantic import validator

class ApiRequests(SQLModel):

    name: str = Field(..., nullable=False)

    @validator("name")
    def remove_trailing_spaces(cls, value):
        if value is not None:
            value = value.strip()
        return value
    
    def _to_dict(self):
        return {
            "name": self.name
        }