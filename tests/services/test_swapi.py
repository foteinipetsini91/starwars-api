import pytest
from unittest.mock import patch, MagicMock
from app.services.swapi import Swapi, CHARACTERS_URL, FILMS_URL, STARSHIPS_URL
from requests.exceptions import HTTPError

@patch("app.services.swapi.requests.get")
@patch("app.services.swapi.BATCH_SIZE", 1)
def test_feed_characters_entity(mock_get, character_mock_data_from_swapi):
    mock_response = MagicMock()
    mock_response.json.return_value = character_mock_data_from_swapi
    mock_get.return_value = mock_response

    generator = Swapi().feed_characters_entity()
    char_lists, char_urls, film_urls, starship_urls = next(generator)
    assert char_lists[0].name == "Test character 1"
    assert char_urls == ["https://swapi.info/api/people/1"]
    assert film_urls == [("https://swapi.info/api/people/1", "https://swapi.info/api/films/1"),
                         ("https://swapi.info/api/people/1", "https://swapi.info/api/films/2")]
    assert starship_urls == [("https://swapi.info/api/people/1", "https://swapi.info/api/starships/12"),
                             ("https://swapi.info/api/people/1", "https://swapi.info/api/starships/22")]


    char_lists, char_urls, film_urls, starship_urls = next(generator)
    assert char_lists[0].name == "Test character 2"
    assert char_urls == ["https://swapi.info/api/people/2"]
    assert film_urls == [("https://swapi.info/api/people/2", "https://swapi.info/api/films/1"),
                         ("https://swapi.info/api/people/2", "https://swapi.info/api/films/2"),
                         ("https://swapi.info/api/people/2", "https://swapi.info/api/films/3")]
    assert starship_urls == []
    mock_get.assert_called_once_with(CHARACTERS_URL)

@patch("app.services.swapi.requests.get")
@patch("app.services.swapi.BATCH_SIZE", 1)
def test_feed_films_entity(mock_get, film_mock_data_from_swapi):
    mock_response = MagicMock()
    mock_response.json.return_value = film_mock_data_from_swapi
    mock_get.return_value = mock_response

    generator = Swapi().feed_films_entity()
    films_list, films_urls, chars_urls, starship_urls= next(generator)
    assert films_list[0].title == "A New Hope"
    assert films_urls == ["https://swapi.info/api/films/1"]
    assert chars_urls == [("https://swapi.info/api/films/1", "https://swapi.info/api/people/1")]
    assert starship_urls == [("https://swapi.info/api/films/1", "https://swapi.info/api/starships/2"),
                             ("https://swapi.info/api/films/1", "https://swapi.info/api/starships/3")]


    films_list, films_urls, chars_urls, starship_urls = next(generator)
    assert films_list[0].title == "The Empire Strikes Back"
    assert films_urls == ["https://swapi.info/api/films/2"]
    assert chars_urls == [("https://swapi.info/api/films/2", "https://swapi.info/api/people/1"),
                         ("https://swapi.info/api/films/2", "https://swapi.info/api/people/2")]
    assert starship_urls == [("https://swapi.info/api/films/2", "https://swapi.info/api/starships/3"),
                             ("https://swapi.info/api/films/2", "https://swapi.info/api/starships/10")]
    mock_get.assert_called_once_with(FILMS_URL)


@patch("app.services.swapi.requests.get")
@patch("app.services.swapi.BATCH_SIZE", 1)
def test_feed_starship_entity(mock_get, stars_mock_data_from_swapi):
    mock_response = MagicMock()
    mock_response.json.return_value = stars_mock_data_from_swapi
    mock_get.return_value = mock_response

    generator = Swapi().feed_starship_entity()
    starship_list, starship_urls, films_urls, chars_urls = next(generator)
    assert starship_list[0].name == "CR90 corvette"
    assert starship_urls == ["https://swapi.info/api/starships/2"]
    assert films_urls == [("https://swapi.info/api/starships/2", "https://swapi.info/api/films/1"),
                         ("https://swapi.info/api/starships/2", "https://swapi.info/api/films/3"),
                         ("https://swapi.info/api/starships/2", "https://swapi.info/api/films/6")]
    assert chars_urls == []


    starship_list, starship_urls, films_urls, chars_urls = next(generator)
    assert starship_list[0].name == "Star Destroyer"
    assert starship_urls == ["https://swapi.info/api/starships/3"]
    assert films_urls == [("https://swapi.info/api/starships/3", "https://swapi.info/api/films/1")]
    assert chars_urls == []
    mock_get.assert_called_once_with(STARSHIPS_URL)

@patch("app.services.swapi.requests.get")
def test_fetch_resources_http_error(mock_get):
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = HTTPError("some error")
    mock_get.return_value = mock_response

    swapi = Swapi()
    with pytest.raises(HTTPError):
        swapi._fetch_resources(CHARACTERS_URL)

@patch("app.services.swapi.BATCH_SIZE", 3)
def test_chunks():
    some_data = [1,2,3,4]
    chunks = list(Swapi()._chunks(some_data))
    assert chunks == [[1,2,3],[4]]
