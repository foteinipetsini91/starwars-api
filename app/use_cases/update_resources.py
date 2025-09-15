from typing import Any
from app.repositories.Irepository import IRepository
from app.use_cases.Iusecase import IUseCase

   
class UpdateResources(IUseCase):
    
    def __init__(self, resource: Any, repo: IRepository, field_to_update: str, field_value: str):
        self.resource = resource
        self.repo = repo
        self.field_to_update = field_to_update
        self.field_value = field_value

    def trigger_usecase(self):
        try:
            updated_vote = self._update_resource_vote_field()

        except Exception as e:
            print(f"Error in trigger_usecase: {e}")
            raise
        return { 
                "results": updated_vote or []
            }
    
    def _update_resource_vote_field(self):        
        updated_vote = self.repo.update_resource_field(
            self.resource, self.field_to_update, self.field_value)
        return [] if updated_vote is None else updated_vote

