"""Rewrite questions into British English with a hand-made word list.

Only spelling and vocabulary are changed; grammar is not. Words with
several meanings (e.g. "fall", "gas", "program") are left out on purpose,
because replacing them would often produce wrong sentences.
"""

import re

# Same word, different spelling.
US_TO_UK_SPELLING: dict[str, str] = {
    "color": "colour", "colors": "colours", "colored": "coloured", "colorful": "colourful",
    "favorite": "favourite", "favorites": "favourites",
    "honor": "honour", "honors": "honours", "honored": "honoured",
    "labor": "labour", "neighbor": "neighbour", "neighbors": "neighbours",
    "neighborhood": "neighbourhood", "behavior": "behaviour", "behaviors": "behaviours",
    "harbor": "harbour", "humor": "humour", "flavor": "flavour", "rumor": "rumour",
    "vapor": "vapour", "armor": "armour",
    "center": "centre", "centers": "centres", "centered": "centred",
    "theater": "theatre", "theaters": "theatres",
    "kilometer": "kilometre", "kilometers": "kilometres", "liter": "litre", "liters": "litres",
    "fiber": "fibre", "defense": "defence", "offense": "offence",
    "organize": "organise", "organized": "organised",
    "organization": "organisation", "organizations": "organisations",
    "recognize": "recognise", "recognized": "recognised",
    "realize": "realise", "realized": "realised", "civilization": "civilisation",
    "analyze": "analyse", "analyzed": "analysed",
    "catalog": "catalogue", "analog": "analogue",
    "traveled": "travelled", "traveling": "travelling", "traveler": "traveller",
    "canceled": "cancelled", "labeled": "labelled", "modeling": "modelling",
    "gray": "grey", "aluminum": "aluminium", "jewelry": "jewellery",
    "plow": "plough", "mold": "mould", "skeptical": "sceptical", "maneuver": "manoeuvre",
}

# Different word for the same thing.
US_TO_UK_VOCABULARY: dict[str, str] = {
    "apartment": "flat", "apartments": "flats",
    "elevator": "lift", "elevators": "lifts",
    "truck": "lorry", "trucks": "lorries",
    "movie": "film", "movies": "films",
    "soccer": "football", "vacation": "holiday", "gasoline": "petrol",
    "sidewalk": "pavement", "railroad": "railway", "railroads": "railways",
    "parking lot": "car park", "cell phone": "mobile phone", "zip code": "postcode",
    "candy": "sweets", "diaper": "nappy", "flashlight": "torch",
    "garbage": "rubbish", "trash": "rubbish", "math": "maths",
    "counterclockwise": "anticlockwise", "eggplant": "aubergine", "zucchini": "courgette",
    "pants": "trousers", "downtown": "city centre",
}

US_TO_UK: dict[str, str] = {**US_TO_UK_SPELLING, **US_TO_UK_VOCABULARY}

# One regex that matches any key as a whole word. Longest keys come first,
# so a phrase like "parking lot" is matched before a shorter key could be.
_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(k) for k in sorted(US_TO_UK, key=len, reverse=True)) + r")\b",
    flags=re.IGNORECASE,
)


def to_uk_english(text: str) -> tuple[str, list[str]]:
    """Replace US spellings and words with British ones.

    Lowercase matches are replaced, and so is a capitalised match at the very
    start of the text. Other capitalised matches are probably names
    ("Pearl Harbor", "Lincoln Center") and are kept.

    Returns the converted text and the list of US words that were replaced.
    """
    changes: list[str] = []

    def replace(match: re.Match) -> str:
        word = match.group(0)
        if word.islower():
            replacement = US_TO_UK[word]
        elif match.start() == 0 and word[0].isupper() and word[1:].islower():
            replacement = US_TO_UK[word.lower()].capitalize()
        else:
            return word  # probably a name: leave it unchanged
        changes.append(word.lower())
        return replacement

    return _PATTERN.sub(replace, text), changes
