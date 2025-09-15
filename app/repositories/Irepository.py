from abc import ABC
from abc import abstractmethod
from typing import List, Any


class IRepository(ABC):
        
    @abstractmethod
    def bulk_add(self, resource: List[Any] ):
        raise NotImplementedError
    
    @abstractmethod
    def read_many_rows(self, resource: List[Any] ):
        raise NotImplementedError
    
    @abstractmethod
    def read_one_row_filter(self, resource: List[Any]):
        raise NotImplementedError
    
    @abstractmethod
    def update_resource_field(self, resource: type, field_to_update:str, value:str):
        raise NotImplementedError
