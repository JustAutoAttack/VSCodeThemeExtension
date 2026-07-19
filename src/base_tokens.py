# Generic token colors, cross-language
def tokens(p):
    return [
        {
            "name": "Comments",
            "scope": ["comment", "punctuation.definition.comment"],
            "settings": {"foreground": p["comment"], "fontStyle": "italic"},
        },
        {
            "name": "Keywords",
            "scope": ["keyword", "storage.type", "storage.modifier"],
            "settings": {"foreground": p["blue"]},
        },
        {
            "name": "Functions & Tags",
            "scope": ["entity.name.function", "entity.name.tag"],
            "settings": {"foreground": p["cyan"]},
        },
        {
            "name": "Strings & Literals",
            "scope": ["string", "constant.numeric", "constant.language"],
            "settings": {"foreground": p["fg"]},
        },
        {
            "name": "Types & Classes",
            "scope": [
                "entity.name.type",
                "entity.name.type.interface",
                "entity.name.type.class",
                "support.type",
                "support.class",
            ],
            "settings": {"foreground": p["purple"]},
        },
        {
            "name": "Interface / Params",
            "scope": [
                "meta.interface entity.name.variable",
                "variable.parameter",
                "entity.other.attribute-name",
            ],
            "settings": {"foreground": p["green"]},
        },
        {
            "name": "Variables / Members",
            "scope": ["variable", "variable.other.member", "variable.other.property"],
            "settings": {"foreground": p["pink"]},
        },
    ]
