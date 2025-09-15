import pytest
from unittest.mock import patch, MagicMock
from app.use_cases.retrieve_resources import RetriveResources
from app.services.swapi import Swapi
from app.entities.character import Character
from app.entities.film import Film
from app.entities.starship import Starship
from app.entities.joinings import CharacterFilmJoin, CharacterStarshipJoin, FilmStarshipJoin



# characters_chunk = [
#     Character(
#         name="test character 1",
#         height="1",
#         mass="2",
#         hair_color="brown",
#         skin_color="purple",
#         eye_color="blue",
#         birth_year="somebirth",
#         gender="female"
#     ),
#     Character(
#         name="test character 2",
#         height="1",
#         mass="2",
#         hair_color="brown",
#         skin_color="yellow",
#         eye_color="blue",
#         birth_year="somebirth",
#         gender="male"
#     )
# ]

# films_chunk = [
#     Film(
#         title="Film title 1",
#         episode_id=3,
#         opening_crawl="aa",
#         director="Paul",
#         producer="produces",
#         release_date="somedate"
#     )
# ]

# starship_chunk = [
#     Starship(
#         name="starship 1",
#         model="test",
#         manufacturer=""
#     )
# ]



def test_retrive_resources_usecase():

    mock_repo = MagicMock()
    mock_repo.total_counts_of_resources.return_value = 5
    mock_repo.read_many_rows.return_value = ["row1", "row2"]
    
    usecase = RetriveResources(resource=Character, 
                               repo=mock_repo,
                               page=1,
                               per_page=2)
    result = usecase.trigger_usecase()
    assert result["page"] == 1
    assert result["per_page"] == 2
    assert result["count"] == 2
    assert result["total_count"] == 5
    assert result["results"] == ["row1", "row2"]

def test_retrive_resources_usecase_empty():

    mock_repo = MagicMock()
    mock_repo.total_counts_of_resources.return_value = 0
    mock_repo.read_many_rows.return_value = None
    
    usecase = RetriveResources(resource=Character, 
                               repo=mock_repo,
                               page=1,
                               per_page=2)
    result = usecase.trigger_usecase()
    assert result["page"] == 1
    assert result["per_page"] == 2
    assert result["count"] == 0
    assert result["total_count"] == 0
    assert result["results"] == []


# def test_trigger_usecase_exception():
#     mock_repo = MagicMock()
#     mock_repo.bulk_add.side_effect = Exception("Some exception")
#     usecase = PopulateResources(Swapi, repo=mock_repo)

#     with pytest.raises(Exception, match="Some exception"):
#         usecase.trigger_usecase()


# @patch.object(Swapi, "feed_characters_entity")
# @patch.object(Swapi, "feed_films_entity")
# def test_insert_joining_entities_in_db(mock_feed_films, mock_feed_chars):
#     repo = MagicMock()
#     usecase = PopulateResources(Swapi, repo)
#     usecase.url_to_id_map = {
#         "chars": {"char_url_1":1},
#         "films": {"film_url_1":5},
#         "starships": {"star_url_1": 3}
#     }
#     mock_feed_chars.return_value = iter(
#         [
#             ([], [], [("char_url_1", "film_url_1")], 
#              [("char_url_1", "star_url_1")]
#             )
#         ]
#     )
#     mock_feed_films.return_value = iter(
#         [
#             ([], [], [], 
#              [("film_url_1", "star_url_1")]
#             )
#         ]
#     )

# 	usecase._insert_joining_entitites_in_db()
#     all_calls = [args[0] for args, _ in repo.bulk_add.call_args_list]
#     entities = [e for call in all_calls for e in call]
#     assert any(isinstance(e, CharacterFilmJoin) for e in entities)
#     assert any(isinstance(e, CharacterStarshipJoin) for e in entities)
#     assert any(isinstance(e, FilmStarshipJoin) for e in entities)

