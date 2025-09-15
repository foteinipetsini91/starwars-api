import pytest

@pytest.fixture
def character_mock_data_from_swapi():
    return [
	{
		"name": "Test character 1",
		"height": "172",
		"mass": "77",
		"hair_color": "blond",
		"skin_color": "fair",
		"eye_color": "blue",
		"birth_year": "19BBY",
		"gender": "male",
		"homeworld": "https://swapi.info/api/planets/1",
		"films": [
			"https://swapi.info/api/films/1",
			"https://swapi.info/api/films/2"
		],
		"species": [],
		"vehicles": [
			"https://swapi.info/api/vehicles/14",
			"https://swapi.info/api/vehicles/30"
		],
		"starships": [
			"https://swapi.info/api/starships/12",
			"https://swapi.info/api/starships/22"
		],
		"created": "2014-12-09T13:50:51.644000Z",
		"edited": "2014-12-20T21:17:56.891000Z",
		"url": "https://swapi.info/api/people/1"
	},
	{
		"name": "Test character 2",
		"height": "167",
		"mass": "75",
		"hair_color": "n/a",
		"skin_color": "gold",
		"eye_color": "yellow",
		"birth_year": "112BBY",
		"gender": "n/a",
		"homeworld": "https://swapi.info/api/planets/1",
		"films": [
			"https://swapi.info/api/films/1",
			"https://swapi.info/api/films/2",
			"https://swapi.info/api/films/3",
		],
		"species": ["https://swapi.info/api/species/2"],
		"vehicles": [],
		"starships": [],
		"created": "2014-12-10T15:10:51.357000Z",
		"edited": "2014-12-20T21:17:50.309000Z",
		"url": "https://swapi.info/api/people/2"
	}]

@pytest.fixture
def film_mock_data_from_swapi():
    return [
	{
		"title": "A New Hope",
		"episode_id": 4,
		"opening_crawl": "It is a period of civil war.\r\nRebel spaceships, striking\r\nfrom a hidden base, have won\r\ntheir first victory against\r\nthe evil Galactic Empire.\r\n\r\nDuring the battle, Rebel\r\nspies managed to steal secret\r\nplans to the Empire's\r\nultimate weapon, the DEATH\r\nSTAR, an armored space\r\nstation with enough power\r\nto destroy an entire planet.\r\n\r\nPursued by the Empire's\r\nsinister agents, Princess\r\nLeia races home aboard her\r\nstarship, custodian of the\r\nstolen plans that can save her\r\npeople and restore\r\nfreedom to the galaxy....",
		"director": "George Lucas",
		"producer": "Gary Kurtz, Rick McCallum",
		"release_date": "1977-05-25",
		"characters": [
			"https://swapi.info/api/people/1",
	
		],
		"planets": [],
		"starships": [
			"https://swapi.info/api/starships/2",
			"https://swapi.info/api/starships/3"
		],
		"vehicles": [
			"https://swapi.info/api/vehicles/4"
		],
		"species": [
			"https://swapi.info/api/species/1"
		],
		"created": "2014-12-10T14:23:31.880000Z",
		"edited": "2014-12-20T19:49:45.256000Z",
		"url": "https://swapi.info/api/films/1"
	},
	{
		"title": "The Empire Strikes Back",
		"episode_id": 5,
		"opening_crawl": "It is a dark time for the\r\nRebellion. Although the Death\r\nStar has been destroyed,\r\nImperial troops have driven the\r\nRebel forces from their hidden\r\nbase and pursued them across\r\nthe galaxy.\r\n\r\nEvading the dreaded Imperial\r\nStarfleet, a group of freedom\r\nfighters led by Luke Skywalker\r\nhas established a new secret\r\nbase on the remote ice world\r\nof Hoth.\r\n\r\nThe evil lord Darth Vader,\r\nobsessed with finding young\r\nSkywalker, has dispatched\r\nthousands of remote probes into\r\nthe far reaches of space....",
		"director": "Irvin Kershner",
		"producer": "Gary Kurtz, Rick McCallum",
		"release_date": "1980-05-17",
		"characters": [
			"https://swapi.info/api/people/1",
			"https://swapi.info/api/people/2",
		],
		"planets": [],
		"starships": [
			"https://swapi.info/api/starships/3",
			"https://swapi.info/api/starships/10",
		],
		"vehicles": [],
		"species": [],
		"created": "2014-12-12T11:26:24.656000Z",
		"edited": "2014-12-15T13:07:53.386000Z",
		"url": "https://swapi.info/api/films/2"
	}]

@pytest.fixture
def stars_mock_data_from_swapi():
    return [
	{
		"name": "CR90 corvette",
		"model": "CR90 corvette",
		"manufacturer": "Corellian Engineering Corporation",
		"cost_in_credits": "3500000",
		"length": "150",
		"max_atmosphering_speed": "950",
		"crew": "30-165",
		"passengers": "600",
		"cargo_capacity": "3000000",
		"consumables": "1 year",
		"hyperdrive_rating": "2.0",
		"MGLT": "60",
		"starship_class": "corvette",
		"pilots": [],
		"films": [
			"https://swapi.info/api/films/1",
			"https://swapi.info/api/films/3",
			"https://swapi.info/api/films/6"
		],
		"created": "2014-12-10T14:20:33.369000Z",
		"edited": "2014-12-20T21:23:49.867000Z",
		"url": "https://swapi.info/api/starships/2"
	},
	{
		"name": "Star Destroyer",
		"model": "Imperial I-class Star Destroyer",
		"manufacturer": "Kuat Drive Yards",
		"cost_in_credits": "150000000",
		"length": "1,600",
		"max_atmosphering_speed": "975",
		"crew": "47,060",
		"passengers": "n/a",
		"cargo_capacity": "36000000",
		"consumables": "2 years",
		"hyperdrive_rating": "2.0",
		"MGLT": "60",
		"starship_class": "Star Destroyer",
		"pilots": [],
		"films": [
			"https://swapi.info/api/films/1"
		],
		"created": "2014-12-10T15:08:19.848000Z",
		"edited": "2014-12-20T21:23:49.870000Z",
		"url": "https://swapi.info/api/starships/3"
	}]