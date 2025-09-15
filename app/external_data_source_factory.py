from app.services.swapi import Swapi

external_data_source = {
    "swapi": Swapi
}

@staticmethod
def get_external_data_source_class(identifier):
    cls = external_data_source.get(identifier) 
    if cls is None:
        print("The input identifier of external source does not exist.")
        raise ValueError(f"external identifier does not exist in the factory")
    return cls