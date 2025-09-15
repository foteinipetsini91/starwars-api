import pytest
from unittest.mock import MagicMock
from app.use_cases.update_resources import UpdateResources
from app.entities.character import Character

def test_update_resources_usecase():

    mock_repo = MagicMock()
    mock_repo.update_resource_field.return_value = ["updated_row1"]
    # mock_repo.read_many_rows.return_value = ["row1", "row2"]
    
    usecase = UpdateResources(resource=Character, 
                               repo=mock_repo,
                               field_to_update="vote",
                               field_value="some_value")
    result = usecase.trigger_usecase()
    assert result["results"] == ["updated_row1"]

def test_update_resources_usecase_empty():

    mock_repo = MagicMock()
    mock_repo.update_resource_field.return_value = None
    
    usecase = UpdateResources(resource=Character, 
                               repo=mock_repo,
                               field_to_update="vote",
                               field_value="some_value")
    result = usecase.trigger_usecase()
    assert result["results"] == []
