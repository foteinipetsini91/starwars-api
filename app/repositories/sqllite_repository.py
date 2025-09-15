from sqlmodel import create_engine, Session, SQLModel, select
from app.repositories.Irepository import IRepository
from sqlalchemy.exc import SQLAlchemyError, OperationalError, IntegrityError
from typing import List, Any
from sqlalchemy import func


SQLLITE_FILE_NAME = "starwars.db"
SQLLITE_URL = f"sqlite:///{SQLLITE_FILE_NAME}"

CONNECT_ARGS = {"check_same_thread": False}
ENGINE = create_engine(SQLLITE_URL, connect_args=CONNECT_ARGS)

class SqlLiteRepository(IRepository):

    def __init__(self):
        self.engine = ENGINE
        self.session = None

    def __enter__(self):
        try:
            self.session = Session(self.engine)
            return self
        except OperationalError as e:
            print(f"Most probably a connection issue: {e}")
            raise
        except SQLAlchemyError as e:
            print(f"Generic database error: {e}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            self.session.close
        

    def create_db_and_tables(self):
        SQLModel.metadata.create_all(self.engine)

    def drop_db_and_tables(self):
        SQLModel.metadata.drop_all(self.engine)


    def bulk_add(self, resources: List[Any]):
        try:
            self.session.add_all(resources)
            self.session.commit()
            for obj in resources:
                self.session.refresh(obj)
            return resources
        except IntegrityError as e:
            self.session.rollback()
            print(f"Integrity error: {e}")
            raise
        except SQLAlchemyError as e:
            self.session.rollback()
            print(f"General db error in bulk add: {e}")
            raise


    def read_many_rows(self, resources: type, offset: int, limit: int):
        try:
            results = self.session.exec(select(resources).offset(offset).limit(limit)).all()
            return results
        except IntegrityError as e:
            self.session.rollback()
            print(f"Integrity error: {e}")
            raise
        except SQLAlchemyError as e:
            self.session.rollback()
            print(f"General db error in reading many rows: {e}")
            raise

    def total_counts_of_resources(self, resources: type):
        try:
            results = self.session.exec(select(func.count(resources.id))).one()
            return results
        except IntegrityError as e:
            self.session.rollback()
            print(f"Integrity error: {e}")
            raise
        except SQLAlchemyError as e:
            self.session.rollback()
            print(f"General db error in total count: {e}")
            raise

    def read_one_row_filter(self, resource: type, name: str):
        try:    
            if resource.__name__ == "Film":
                query = select(resource).where(resource.title.ilike(f"%{name}%"))   
            else:
                query = select(resource).where(resource.name.ilike(f"%{name}%"))
            results = self.session.exec(query).all()
            return results
        except IntegrityError as e:
            self.session.rollback()
            print(f"Integrity error: {e}")
            raise
        except SQLAlchemyError as e:
            self.session.rollback()
            print(f"General db error in reading with filter: {e}")
            raise
    
    def update_resource_field(self, resource: type, field_to_update:str, value:str):
        try:
            if resource.__name__ == "Film":
                query = select(resource).where(resource.title == value) 
            else:
                query = select(resource).where(resource.name == value)
            results = self.session.exec(query)
            row_to_update = results.first()
            if row_to_update is None:
                return None
            old_row = getattr(row_to_update, field_to_update)
            setattr(row_to_update, field_to_update, old_row+1 )
            self.session.add(row_to_update)
            self.session.commit()
            self.session.refresh(row_to_update)
            
            return row_to_update
        except IntegrityError as e:
            self.session.rollback()
            print(f"Integrity error during updating: {e}")
            raise
        except SQLAlchemyError as e:
            self.session.rollback()
            print(f"General db error during updating: {e}")
            raise
