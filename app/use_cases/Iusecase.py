from abc import ABC
from abc import abstractmethod
from typing import List, Any
from app.repositories.Irepository import IRepository


class IUseCase(ABC):
        
    @abstractmethod
    def trigger_usecase(self, repo: IRepository ):
        raise NotImplementedError
