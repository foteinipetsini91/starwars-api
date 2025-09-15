import pytest
from unittest.mock import patch, MagicMock

from app.use_cases.update_resources import UpdateResources
from app.entities.character import Character
from fastapi.testclient import TestClient
from app.routers.starwars import router

from fastapi import FastAPI

app= FastAPI()
app.include_router(router)

client = TestClient(app)

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.PopulateResources")
def test_create_entities_success(mock_usecase_cls, mock_repo_cls):
    mock_repo = MagicMock()
    mock_repo_cls.return_value.__enter__.return_value = mock_repo

    mock_usecase = MagicMock()
    mock_usecase.trigger_usecase.return_value = {
        "characters": 2,
        "films": 1,
        "starships": 1
    }
    mock_usecase_cls.return_value = mock_usecase
    response = client.post("/add_entities?source=swapi")

    assert response.status_code == 201
    json_data = response.json()
    assert json_data["message"] == "Data inserted succesfully"
    assert json_data["summary"]["characters"] == 2
    assert json_data["summary"]["films"] == 1
    assert json_data["summary"]["starships"] == 1
    mock_usecase.trigger_usecase.assert_called_once()
    mock_repo_cls.return_value.__enter__.assert_called_once()


@patch("app.routers.starwars.get_external_data_source_class")
def test_create_entities_fail(mock_factory):
    mock_factory.side_effect = ValueError("external identifier does not exist")
    response = client.post("/add_entities?source=invalid")

    assert response.status_code == 500
    assert "external identifier does not exist" in response.json()["detail"]


@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.RetriveResources")
def test_get_resource_success(mock_usecase_cls, mock_repo_cls):
    mock_repo = MagicMock()
    mock_repo_cls.return_value.__enter__.return_value = mock_repo

    mock_usecase = MagicMock()
    mock_usecase.trigger_usecase.return_value = {
        "page":1,
        "per_page":3,
        "count":1,
        "total_count":1,
        "results": [Character(name="test char 1", height="1")]
    }
    mock_usecase_cls.return_value = mock_usecase
    response = client.get("/resources/characters?page=1&per_page=3")

    assert response.status_code == 200
    json_data = response.json()
    assert json_data["page"] == 1
    assert json_data["per_page"] == 3
    assert json_data["count"] == 1
    assert json_data["total_count"] == 1
    assert json_data["results"][0]["name"] == "test char 1"
    mock_usecase.trigger_usecase.assert_called_once()
    mock_repo_cls.return_value.__enter__.assert_called_once()

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.RetriveResources")
def test_get_resource_fail_no_data(mock_usecase_cls, mock_repo_cls):
    mock_repo = MagicMock()
    mock_repo_cls.return_value.__enter__.return_value = mock_repo

    mock_usecase = MagicMock()
    mock_usecase.trigger_usecase.return_value = {
        "page":1,
        "per_page":3,
        "count":0,
        "total_count":0,"results": []}
    mock_usecase_cls.return_value = mock_usecase
    response = client.get("/resources/characters?page=1&per_page=3")

    assert response.status_code == 404
    json_data = response.json()
    print(json_data)
    assert json_data["message"] == "No data records for Character"

    mock_usecase.trigger_usecase.assert_called_once()
    mock_repo_cls.return_value.__enter__.assert_called_once()

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.RetriveResources")
def test_get_resource_exception(mock_usecase_cls, mock_repo_cls):
    mock_repo_cls.return_value.__enter__.return_value = MagicMock()
    mock_usecase_cls.return_value.trigger_usecase.side_effect = Exception("some error")

    response = client.get("/resources/characters?page=1&per_page=10")
    assert response.status_code == 500
    assert "some error" in response.json()["detail"]

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.RetriveResourcesByFilter")
def test_get_resource_by_filter_success(mock_usecase_cls, mock_repo_cls):
    mock_repo = MagicMock()
    mock_repo_cls.return_value.__enter__.return_value = mock_repo

    mock_usecase = MagicMock()
    mock_usecase.trigger_usecase.return_value = {
        "results": [Character(name="Luke", height="172", mass="77", hair_color="blond",
                              skin_color="fair", eye_color="blue", birth_year="JJ", gender="male")],
        "page": 1,
        "per_page": 10,
        "count": 1,
        "total_count": 1
    }
    mock_usecase_cls.return_value = mock_usecase

    response = client.get("/resources/search/characters?name=Luke")
    assert response.status_code == 200
    data = response.json()
    assert len(data["results"]) == 1
    assert data["results"][0]["name"] == "Luke"

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.RetriveResourcesByFilter")
def test_get_resource_by_filter_not_found(mock_usecase_cls, mock_repo_cls):
    mock_repo_cls.return_value.__enter__.return_value = MagicMock()
    mock_usecase_cls.return_value.trigger_usecase.return_value = {
        "results": [],
        "page": 1,
        "per_page": 10,
        "count": 0,
        "total_count": 0
    }

    response = client.get("/resources/search/characters?name=Luke")
    assert response.status_code == 404
    assert "No matching records" in response.json()["message"]

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.RetriveResourcesByFilter")
def test_get_resource_by_filter_exception(mock_usecase_cls, mock_repo_cls):
    mock_repo_cls.return_value.__enter__.return_value = MagicMock()
    mock_usecase_cls.return_value.trigger_usecase.side_effect = Exception("some error")

    response = client.get("/resources/search/characters?name=Luke")
    assert response.status_code == 500
    assert "some error" in response.json()["detail"]


@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.UpdateResources")
def test_vote_resource_success(mock_usecase_cls, mock_repo_cls):
    mock_repo = MagicMock()
    mock_repo_cls.return_value.__enter__.return_value = mock_repo

    # Fake trigger_usecase returning a Pydantic object
    mock_usecase = MagicMock()
    updated_character = Character(
        name="Luke", height="172", mass="77", hair_color="blond",
        skin_color="fair", eye_color="blue", birth_year="19BBY", gender="male"
    )
    mock_usecase.trigger_usecase.return_value = {
        "results": updated_character
    }
    mock_usecase_cls.return_value = mock_usecase

    # Fake request
    request_data = {"name": "Luke"}
    response = client.put("/resources/vote/characters", json=request_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["results"]["name"] == "Luke"
    assert "updated" in data["message"]

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.UpdateResources")
def test_vote_resource_not_found(mock_usecase_cls, mock_repo_cls):
    mock_repo_cls.return_value.__enter__.return_value = MagicMock()
    mock_usecase_cls.return_value.trigger_usecase.return_value = {
        "results": None
    }

    request_data = {"name": "Unknown"}
    response = client.put("/resources/vote/characters", json=request_data)
    
    assert response.status_code == 404
    assert "Nothing is updated" in response.json()["message"]

@patch("app.routers.starwars.SqlLiteRepository")
@patch("app.routers.starwars.UpdateResources")
def test_vote_resource_exception(mock_usecase_cls, mock_repo_cls):
    mock_repo_cls.return_value.__enter__.return_value = MagicMock()
    mock_usecase_cls.return_value.trigger_usecase.side_effect = Exception("some error")

    request_data = {"name": "Luke"}
    response = client.put("/resources/vote/characters", json=request_data)
    
    assert response.status_code == 500
    assert "some error" in response.json()["detail"]