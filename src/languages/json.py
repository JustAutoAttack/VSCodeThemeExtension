def tokens(p):
    return [
        {
            "name": "JSON Keys",
            "scope": ["support.type.property-name.json"],
            "settings": {"foreground": p["green"]},
        },
        {
            "name": "JSON Values",
            "scope": [
                "string.quoted.json",
                "constant.numeric.json",
                "constant.language.json",
            ],
            "settings": {"foreground": p["fg"]},
        },
    ]
