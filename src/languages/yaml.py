from types import Palette


def tokens(p: Palette):
    return [
        {
            "name": "YAML Keys",
            "scope": ["entity.name.tag.yaml", "support.type.property-name.yaml"],
            "settings": {"foreground": p["green"]},
        },
        {
            "name": "YAML Values",
            "scope": [
                "string.quoted.yaml",
                "constant.numeric.yaml",
                "constant.language.yaml",
            ],
            "settings": {"foreground": p["fg_1"]},
        },
        {
            "name": "YAML Keywords",
            "scope": ["keyword.control.yaml"],
            "settings": {"foreground": p["keyword"]},
        },
    ]
