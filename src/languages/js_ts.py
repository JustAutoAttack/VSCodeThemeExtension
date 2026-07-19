def tokens(p):
    return [
        {
            "name": "JS/TS Functions",
            "scope": [
                "entity.name.function.js",
                "entity.name.function.ts",
                "support.function.js",
                "support.function.ts",
            ],
            "settings": {"foreground": p["cyan"]},
        },
        {
            "name": "JS/TS Classes",
            "scope": [
                "entity.name.class.js",
                "entity.name.class.ts",
                "support.class.js",
                "support.class.ts",
            ],
            "settings": {"foreground": p["purple"]},
        },
        {
            "name": "JS/TS Keywords",
            "scope": [
                "keyword.control.js",
                "keyword.control.ts",
                "storage.type.js",
                "storage.type.ts",
                "storage.modifier.js",
                "storage.modifier.ts",
            ],
            "settings": {"foreground": p["blue"]},
        },
        {
            "name": "JS/TS Template Strings",
            "scope": [
                "string.template.js",
                "string.template.ts",
            ],
            "settings": {"foreground": p["fg"]},
        },
        {
            "name": "JS/TS Template Punctuation",
            "scope": [
                "punctuation.definition.template-expression.begin.js",
                "punctuation.definition.template-expression.end.js",
                "punctuation.definition.template-expression.begin.ts",
                "punctuation.definition.template-expression.end.ts",
            ],
            "settings": {"foreground": p["cyan"]},
        },
        {
            "name": "JS/TS Constants & Literals",
            "scope": [
                "constant.language.js",
                "constant.language.ts",
                "constant.numeric.js",
                "constant.numeric.ts",
                "string.quoted.single.js",
                "string.quoted.single.ts",
                "string.quoted.double.js",
                "string.quoted.double.ts",
            ],
            "settings": {"foreground": p["fg"]},
        },
        {
            "name": "JS/TS Built-ins",
            "scope": [
                "variable.other.object.js meta.function-call.js",
                "variable.other.object.ts meta.function-call.ts",
                "variable.language.this.js",
                "variable.language.this.ts",
            ],
            "settings": {"foreground": p["gold"]},
        },
    ]
