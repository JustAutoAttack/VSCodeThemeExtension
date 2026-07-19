def tokens(p):
    return [
        {
            "name": "Python Functions",
            "scope": ["entity.name.function.python"],
            "settings": {"foreground": p["cyan"]},
        },
        {
            "name": "Python Classes",
            "scope": ["entity.name.class.python"],
            "settings": {"foreground": p["purple"]},
        },
        {
            "name": "Python Keywords",
            "scope": ["keyword.control.python", "storage.type.python"],
            "settings": {"foreground": p["blue"]},
        },
        {
            "name": "Python Constants",
            "scope": ["constant.language.python", "constant.numeric.python"],
            "settings": {"foreground": p["fg"]},
        },
        {
            "name": "Python Dict Keys",
            "scope": ["meta.mapping.key.python", "variable.other.key.python"],
            "settings": {"foreground": p["green"]},
        },
    ]
