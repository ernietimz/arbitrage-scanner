import re


def normalize_team_name(name: str) -> str:
    """
    Normalize team names so different bookmakers
    are more likely to match.
    """

    name = name.lower()

    replacements = {
        "fc": "",
        "cf": "",
        "sc": "",
        "ac": "",
        "afc": "",
        "club": "",
        "football club": "",
        ".": "",
        ",": "",
        "-": " ",
        "_": " ",
    }

    for old, new in replacements.items():
        name = name.replace(old, new)

    name = re.sub(r"\s+", " ", name)

    return name.strip()