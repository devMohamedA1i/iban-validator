import json

from fin_iban_validator import format_iban, validate_bic, validate_card, validate_iban
from fin_iban_validator.cli import main


def test_iban_mod97():
    assert validate_iban("GB29 NWBK 6016 1331 9268 19")["valid"] is True
    assert validate_iban("DE89370400440532013000")["valid"] is True
    assert validate_iban("GB29NWBK60161331926818")["valid"] is False
    assert format_iban("GB29NWBK60161331926819") == "GB29 NWBK 6016 1331 9268 19"


def test_bic_and_cards():
    bic = validate_bic("DEUTDEFF500")
    assert bic["valid"] is True and bic["bank"] == "DEUT" and bic["branch"] == "500"
    visa = validate_card("4111 1111 1111 1111")
    assert visa["valid"] is True and visa["brand"] == "Visa"
    assert validate_card("4111111111111112")["valid"] is False
    assert validate_card("378282246310005")["brand"] == "American Express"


def test_cli(capsys):
    assert main(["iban", "GB29NWBK60161331926819", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["country"] == "GB"
    assert main(["card", "4111111111111112"]) == 1
