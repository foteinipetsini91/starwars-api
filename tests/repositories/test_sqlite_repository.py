import pytest
from sqlmodel import SQLModel, Session, create_engine
from app.repositories.sqllite_repository import SqlLiteRepository
from app.entities.character import Character
from app.entities.film import Film
from unittest.mock import patch
from sqlalchemy.exc import SQLAlchemyError, OperationalError, IntegrityError

TEST_ENGINE = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})

@pytest.fixture
def repo():
    SQLModel.metadata.create_all(TEST_ENGINE)
    repo = SqlLiteRepository()
    repo.engine = TEST_ENGINE
    yield repo
    SQLModel.metadata.drop_all(TEST_ENGINE)

def test_bulk_add_and_read(repo):
    char1 = Character(name="Luke", height="172", mass="77", hair_color="blond", 
                      skin_color="fair", eye_color="blue", birth_year="19BBY", gender="male")
    char2 = Character(name="Leia", height="150", mass="49", hair_color="brown", 
                      skin_color="light", eye_color="brown", birth_year="19BBY", gender="female")
    
    with repo:
        inserted = repo.bulk_add([char1, char2])
        assert len(inserted) == 2
        assert inserted[0].id is not None

        results = repo.read_many_rows(Character, 0, 10)
        assert len(results) == 2
        assert results[0].name == "Luke"
        assert results[1].name == "Leia"

def test_read_one_row_filter_film(repo):
    film = Film(title="The Empire Strikes Back", episode_id=5, opening_crawl="Text", 
                director="Irvin Kershner", producer="Lucasfilm", release_date="1980-05-21")
    
    with repo:
        repo.bulk_add([film])
        results = repo.read_one_row_filter(Film, "Empire")
        assert len(results) == 1
        assert results[0].title == "The Empire Strikes Back"

def test_update_resource_field(repo):
    char = Character(name="Luke", height="172", mass="77", hair_color="blond", 
                     skin_color="fair", eye_color="blue", birth_year="19BBY", gender="male")
    
    with repo:
        repo.bulk_add([char])
        updated = repo.update_resource_field(Character, "votes", "Luke")
        assert updated.votes == 1

def test_total_counts_of_resources(repo):
    char = Character(name="Leia", height="150", mass="49", hair_color="brown",
                     skin_color="light", eye_color="brown", birth_year="19BBY", gender="female")
    with repo:
        repo.bulk_add([char])
        count = repo.total_counts_of_resources(Character)
        assert count == 1

def test_read_one_row_filter(repo):
    char = Character(name="Han", height="180", mass="80", hair_color="black",
                     skin_color="light", eye_color="brown", birth_year="29BBY", gender="male")
    with repo:
        repo.bulk_add([char])
        result = repo.read_one_row_filter(Character, "Han")
        assert len(result) == 1

def test_update_not_found(repo):
    with repo:
        result = repo.update_resource_field(Character, "votes", "nonee")
        assert result is None

def test_update_resource_field_film(repo):
    film = Film(title="Return of the Jedi", episode_id=6, opening_crawl="Text", 
                director="Richard Marquand", producer="Lucasfilm", release_date="1983-05-25")
    
    with repo:
        repo.bulk_add([film])
        updated_film = repo.update_resource_field(Film, "votes", "Return of the Jedi")
        assert updated_film.votes == 1

@patch("app.repositories.sqllite_repository.Session.commit")
def test_bulk_add_exception(mock_commit, repo):
    mock_commit.side_effect = SQLAlchemyError("fail")
    
    char = Character(name="Test", height="100", mass="50", hair_color="n/a",
                     skin_color="green", eye_color="blue", birth_year="0BBY", gender="male")
    with repo:
        with pytest.raises(SQLAlchemyError):
            repo.bulk_add([char])

