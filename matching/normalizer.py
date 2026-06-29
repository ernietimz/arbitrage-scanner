import re


TEAM_ALIASES = {
    # Manchester
    "man utd": "manchester united",
    "manchester utd": "manchester united",
    "man united": "manchester united",
    "man city": "manchester city",

    # Europe
    "psg": "paris saint germain",
    "inter": "inter milan",

    # England
    "sheff utd": "sheffield united",
    "sheff united": "sheffield united",
    "sheff wed": "sheffield wednesday",

    "qpr": "queens park rangers",

    "west brom": "west bromwich albion",

    "wolves": "wolverhampton wanderers",

    "spurs": "tottenham",

    "preston": "preston north end",

    "blackburn": "blackburn rovers",

    "bolton": "bolton wanderers",

    "huddersfield": "huddersfield town",

    "luton": "luton town",

    "plymouth": "plymouth argyle",

    "swindon": "swindon town",

    "fleetwood": "fleetwood town",

    "cheltenham": "cheltenham town",

    "salford": "salford city",

    "derby": "derby county",

    "stoke": "stoke city",

    "cardiff": "cardiff city",

    "grimsby": "grimsby town",

    "lincoln": "lincoln city",

    "oldham": "oldham athletic",
}


REMOVE_WORDS = {
    "fc",
    "cf",
    "afc",
    "bk",
    "fk",
}


def normalize_team_name(name: str):

    name = name.lower()

    for old, new in TEAM_ALIASES.items():
        name = name.replace(old, new)

    name = re.sub(r"[^a-z0-9 ]", " ", name)

    words = []

    for word in name.split():

        if word not in REMOVE_WORDS:
            words.append(word)

    name = " ".join(words)

    name = re.sub(r"\s+", " ", name)

    return name.strip()