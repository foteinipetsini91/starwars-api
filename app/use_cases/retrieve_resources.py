from typing import Any
from app.repositories.Irepository import IRepository
from app.use_cases.Iusecase import IUseCase
from app.entities.character import Character
from app.entities.film import Film
from app.entities.starship import Starship


class RetriveResources(IUseCase):
    
    def __init__(self, resource: Any, repo: IRepository, page:int, per_page: int):
        self.resource = resource
        self.repo = repo
        self.page = page
        self.per_page = per_page
        self.limit = per_page
        self.offset = (page - 1) * per_page

    def trigger_usecase(self):
        try:
            count = self._count_rows_of_a_resource()
            resources = self._get_paginated_results()
        except Exception as e:
            print(f"Error in trigger_usecase: {e}")
            raise
        return {                
                "page": self.page,
                "per_page": self.per_page,
                "count": len(resources),
                "total_count": count,
                "results": resources or []
            }
    
    def _get_paginated_results(self):        
        resources = self.repo.read_many_rows(self.resource, self.offset, self.limit )
        return [] if resources is None else resources
    
    def _count_rows_of_a_resource(self):
        return self.repo.total_counts_of_resources(self.resource)
    
class RetriveResourcesByFilter(IUseCase):
    
    def __init__(self, resource: Any, repo: IRepository, filter_value: str):
        self.resource = resource
        self.repo = repo
        self.filter_value = filter_value

    def trigger_usecase(self):
        try:
            resources = self._get_filtered_result()

        except Exception as e:
            print(f"Error in trigger_usecase: {e}")
            raise
        return { "search" : self.filter_value,
                "count": len(resources),
                "results": resources or []
            }
    
    def _get_filtered_result(self):        
        resources = self.repo.read_one_row_filter(self.resource, self.filter_value)
        return [] if resources is None else resources

