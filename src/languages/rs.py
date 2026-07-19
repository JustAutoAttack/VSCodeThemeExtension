def tokens(p):
    return [
        {
            "name": "RS Functions",
            "scope": ["entity.name.function.rust"],
            "settings": {"foreground": p["cyan"]},
        },
        {
            "name": "RS Structs & Enums",
            "scope": ["entity.name.type.struct.rust", "entity.name.type.enum.rust"],
            "settings": {"foreground": p["purple"]},
        },
        {
            "name": "RS Keywords",
            "scope": ["keyword.control.rust", "storage.type.rust"],
            "settings": {"foreground": p["blue"]},
        },
        {
            "name": "RS Constants",
            "scope": ["constant.language.rust", "constant.numeric.rust"],
            "settings": {"foreground": p["fg"]},
        },
    ]
