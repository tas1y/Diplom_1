import pytest
from praktikum.ingredient import Ingredient
from data import ingredient_test_data


@pytest.mark.parametrize("ingredient_type,name,price", ingredient_test_data)
def test_ingredient_methods(ingredient_type, name, price):
    ingredient = Ingredient(ingredient_type, name, price)

    assert ingredient.get_type() == ingredient_type
    assert ingredient.get_name() == name
    assert ingredient.get_price() == price
    assert isinstance(ingredient.get_name(), str)
    assert isinstance(ingredient.get_price(), float)
