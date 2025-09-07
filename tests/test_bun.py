from praktikum.bun import Bun


class TestBun:

    bun = Bun("brioche bun", 150.0)

    def test_get_name(self):
        assert self.bun.get_name() == "brioche bun"

    def test_get_price(self):
        assert self.bun.get_price() == 150.0

    def test_get_name_type_of_name_str(self):
        assert type(self.bun.get_name()) == str

    def test_get_price_type_of_price_float(self):
        assert type(self.bun.get_price()) == float