from praktikum.burger import Burger


class TestBurger:

    def test_set_buns(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun.get_name() == "brioche bun"

    def test_add_ingredient(self, mock_bun, mock_ingredient):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0].get_name() == "barbecue sauce"

    def test_remove_ingredient(self, mock_bun, mock_ingredient):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1

    def test_move_ingredient(mock_bun, mock_ingredient, mock_ingredient_second):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)          # barbecue sauce
        burger.add_ingredient(mock_ingredient_second)   # cheese
        burger.move_ingredient(1, 0)
        assert burger.ingredients[0].get_name() == 'cheese'
        assert burger.ingredients[1].get_name() == 'barbecue sauce'

    def test_get_price(self, mock_bun, mock_ingredient):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_ingredient)
        total_price = burger.get_price()
        # булка * 2 + 2 ингредиента
        expected_price = (mock_bun.get_price() * 2) + (mock_ingredient.get_price() * 2)
        assert total_price == expected_price

    def test_get_receipt_contains_names(self, mock_bun, mock_ingredient):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        receipt = burger.get_receipt()
        expected_receipt = (
            "(==== brioche bun ====)\n"
            "= sauce barbecue sauce =\n"
            "(==== brioche bun ====)\n\n"
            f"Price: {(mock_bun.get_price() * 2) + mock_ingredient.get_price()}")
        assert receipt == expected_receipt
