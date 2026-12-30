from money import add_paise


def test_add():
    assert add_paise(150, 250) == 400
