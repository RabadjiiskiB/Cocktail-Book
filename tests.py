import pytest

from main import save_to_file, search_drink, choose_a_drink
from unittest.mock import patch, Mock


class TestFile:
    def test_save_to_file(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        save_to_file("Mojito")
        content = (tmp_path / "cocktails.txt").read_text()
        assert content == "Mojito\n"

    def test_search_drink(self):
        with patch("main.requests.get") as fake_get:
            fake_resp = Mock()
            fake_resp.json.return_value = {'drinks':[{'strDrink':'Margarita',},{'strDrink':'Blue Margarita',},{'strDrink':"Tommy's Margarita",},{'strDrink':'Whitecap Margarita',},{'strDrink':'Strawberry Margarita',},{'strDrink':'Smashed Watermelon Margarita',}]}
            fake_get.return_value = fake_resp
            assert search_drink("Margarita") == ['Margarita', 'Blue Margarita', "Tommy's Margarita", 'Whitecap Margarita', 'Strawberry Margarita', 'Smashed Watermelon Margarita']

    def test_drink_not_found(self):
        with patch("main.requests.get") as fake_get:
            fake_resp = Mock()
            fake_resp.json.return_value = {"drinks": None}
            fake_get.return_value = fake_resp
            assert search_drink("asdwascasca") == []

_DRINKS = ['Margarita', 'Blue Margarita', "Tommy's Margarita"]
class TestChoose:
    def test_choose_drink(self):
        assert choose_a_drink(2,_DRINKS) == "Blue Margarita"

    def test_choose_last_drink(self):
        assert choose_a_drink(3,_DRINKS) == "Tommy's Margarita"

    @pytest.mark.parametrize("choice", [0,4,-1])
    def test_choose_invalid(self,choice):
        assert choose_a_drink(choice, _DRINKS) is None