import pytest
from app.external_data_source_factory import get_external_data_source_class
from app.services.swapi import Swapi

def test_external_source_valid():
    cls = get_external_data_source_class("swapi")
    assert cls is Swapi

def test_external_source_invalid():
    with pytest.raises(ValueError, 
                       match="external identifier does not exist in the factory"):
        get_external_data_source_class("invalid_source")