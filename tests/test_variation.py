from src.variation import to_uk_english


def test_simple_spelling_change():
    text, changes = to_uk_english("What color is the flag?")
    assert text == "What colour is the flag?"
    assert changes == ["color"]      #changes records original US word and not the UK replacement


def test_word_inside_other_word_is_not_changed():
    text, changes = to_uk_english("Which city is the capital of Colorado?")
    assert text == "Which city is the capital of Colorado?"
    assert changes == []


def test_capitalised_name_is_not_changed():
    text, changes = to_uk_english("What happened at Pearl Harbor at 1941?")
    assert text == "What happened at Pearl Harbor at 1941?"
    assert changes == []


def test_first_word_keeps_capital_letter():
    text, changes = to_uk_english("Color of the flag?")
    assert text == "Colour of the flag?"
    assert changes == ["color"]

def test_multiword_phrase():
    text, changes = to_uk_english("Where is the parking lot?")
    assert text == "Where is the car park?"
    assert changes == ["parking lot"]
