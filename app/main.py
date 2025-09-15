from fastapi import FastAPI
from app.repositories.sqllite_repository import SqlLiteRepository
from app.routers import starwars


app = FastAPI()

@app.on_event("startup")
def on_startup():
    repo = SqlLiteRepository()
    repo.drop_db_and_tables()
    repo.create_db_and_tables()

app.include_router(starwars.router, prefix="/api")