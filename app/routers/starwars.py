from fastapi import APIRouter, Query, HTTPException, status
from fastapi.responses import JSONResponse
from app.repositories.sqllite_repository import SqlLiteRepository
from app.use_cases.populate_resources import PopulateResources
from app.use_cases.retrieve_resources import RetriveResources, RetriveResourcesByFilter
from app.use_cases.update_resources import UpdateResources
from app.external_data_source_factory import get_external_data_source_class
from app.routers import ResourceName, ResourceMapping
from app.entities.api_requests import ApiRequests


router = APIRouter()

@router.post("/add_entities")
async def create_entities(source: str = "swapi"):
    try:
        external_cls = get_external_data_source_class(source)
        with SqlLiteRepository() as repo:
            usecase = PopulateResources(external_cls, repo)
            summary = usecase.trigger_usecase()
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={"message": "Data inserted succesfully",
                     "summary": summary}
        ) 
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e))
    
@router.get("/resources/{resource_name}")
async def get_resource(resource_name: ResourceName,
                       page: int = Query(1, ge=1),
                       per_page: int = Query(10, ge=0)):
    try:
        resource_cls = ResourceMapping.resource_mapping[resource_name.value]
        with SqlLiteRepository() as repo:
            usecase = RetriveResources(resource_cls, repo, page, per_page)
            resources = usecase.trigger_usecase()
            if not resources["results"]:
                return JSONResponse(
                    status_code=status.HTTP_404_NOT_FOUND,
                    content={
                        "message": "No data records "
                        f"for {resource_cls.__name__ }"
                        }
                    )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={**resources,
                     "results": [r.dict() for r in resources["results"]]}
        ) 
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e))

@router.get("/resources/search/{resource_name}")
async def get_resource(resource_name: ResourceName, name: str):
    try:
        resource_cls = ResourceMapping.resource_mapping[resource_name.value]
        with SqlLiteRepository() as repo:
            usecase = RetriveResourcesByFilter(resource_cls, repo, name)
            resources = usecase.trigger_usecase()
            if not resources["results"]:
                return JSONResponse(
                    status_code=status.HTTP_404_NOT_FOUND,
                    content={
                        "message": f"No matching records "
                        f"in {resource_cls.__name__} with name {name}"
                        }
                    )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                **resources,
                "results": [r.dict() for r in resources["results"]]
            }
        ) 
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e))
    
@router.put("/resources/vote/{resource_name}")
async def vote_resource(resource_name: ResourceName, request: ApiRequests):
    try:
        resource_cls = ResourceMapping.resource_mapping[resource_name.value]
        name = request._to_dict()["name"]
        with SqlLiteRepository() as repo:
            usecase = UpdateResources(resource_cls, repo, "votes", name)
            new_row = usecase.trigger_usecase()
            if not new_row["results"]:
                return JSONResponse(
                    status_code=status.HTTP_404_NOT_FOUND,
                    content={
                        "message": "Nothing is updated. "
                        f"No matching records in {resource_cls.__name__} "
                        f"with name {name}"
                    }
                    )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "results":  new_row["results"].dict(),
                "message": f"updated {resource_cls.__name__} "
                            f"field vote with name {name}"
                }
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )