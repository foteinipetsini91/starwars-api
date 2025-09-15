# StarWars API

A FastAPI project to manage StarWars resources (characters, films, starships) using a SQLite database. The API supports populating, retrieving, searching, and voting on resources.

## Setup

```bash
git clone https://github.com/your-username/starwars-api.git
cd starwars-api
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
## Starting with the application
For the purpose of the assignment, the database data are deleted when the app close/restarted. 
So, when you start the application, the database will be empty. 
First, you can add data by running a **POST** request to `/add_entities`. You can feed the table either by 
curl command or by swaggerUI in this address **http://127.0.0.1:8000/docs**

e.g 
```
curl -X POST "http://127.0.0.1:8000/api/add_entities?source=swapi"
```

## SWAGGER

The app is available here: 
http://127.0.0.1:8000/docs

## Endpoints

| Method | Path                                | Description                                                           |
| ------ | ----------------------------------- | ----------------------------------------------------------------------|
| POST   | `api/add_entities`                     | Populate the database from **SWAPI**. Optional query: `source=swapi`  |
| GET    | `api/resources/{resource_name}`        | Retrieve paginated resources. Query parameters: `page`, `per_page`    |
| GET    | `api/resources/search/{resource_name}` | Search resources by exact or partial match **name**                   |
| PUT    | `api/resources/vote/{resource_name}`   | Increment `votes` for a resource by **name** in request body          |

## Examples

**Retrive data**
```
curl -X 'GET' \
  'http://127.0.0.1:8000/api/resources/characters?page=1&per_page=10' \
  -H 'accept: application/json'
```

**Search by name**
```
curl -X 'GET' \
  'http://127.0.0.1:8000/api/resources/search/characters?name=sss' \
  -H 'accept: application/json'
```

**Vote**
```
curl -X 'PUT' \
  'http://127.0.0.1:8000/api/resources/vote/characters' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Luke"
}'
```

## Testing
To run the tests and check the coverage run:
```
pytest -v --cov=app
```

