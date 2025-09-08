import pytest
from unittest.mock import Mock


@pytest.fixture
def mock_bun():
    mock_bun = Mock()
    mock_bun.get_name.return_value = 'brioche bun'
    mock_bun.get_price.return_value = 150.0
    return mock_bun

@pytest.fixture
def mock_ingredient():
    mock_ingredient = Mock()
    mock_ingredient.get_name.return_value = 'barbecue sauce'
    mock_ingredient.get_price.return_value = 30.0
    mock_ingredient.get_type.return_value = 'SAUCE'
    return mock_ingredient

@pytest.fixture
def mock_ingredient_second():
    mock_ingredient_second = Mock()
    mock_ingredient_second.get_name.return_value = 'cheese'
    mock_ingredient_second.get_price.return_value = 40.0
    mock_ingredient_second.get_type.return_value = 'FILLING'
    return mock_ingredient_second