def tokens(p):
    return [
        {
            "name": "TOML Tables",
            "scope": ["entity.name.section.toml", "support.type.section.toml"],
            "settings": {"foreground": p["purple"]},
        },
        {
            "name": "TOML Keys / Properties",
            "scope": ["variable.other.key.toml", "support.type.property-name.toml"],
            "settings": {"foreground": p["pink"]},
        },
        {
            "name": "TOML Values",
            "scope": [
                "string.quoted.double.toml",
                "string.quoted.single.toml",
                "constant.numeric.toml",
                "constant.language.boolean.toml",
            ],
            "settings": {"foreground": p["fg"]},
        },
        {
            "name": "TOML Inline Table Keys",
            "scope": ["variable.other.key.inline-table.toml"],
            "settings": {"foreground": p["pink"]},
        },
    ]
