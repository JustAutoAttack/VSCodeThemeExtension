def tokens(p):
    return [
        # Comments
        {
            "name": "HTML Comments",
            "scope": ["comment", "punctuation.definition.comment.html"],
            "settings": {"foreground": p["comment"], "fontStyle": "italic"},
        },
        # HTML tags (opening and closing)
        {
            "name": "HTML Tags",
            "scope": [
                "tag.html",  # opening tags
                "meta.tag.block.any.html",  # generic block tags
                "meta.tag.inline.any.html",  # inline tags
                "punctuation.definition.tag.html",  # brackets
            ],
            "settings": {"foreground": p["cyan"]},
        },
        # HTML attributes
        {
            "name": "HTML Attributes",
            "scope": [
                "entity.other.attribute-name.html",
                "support.type.property-name.html",
            ],
            "settings": {"foreground": p["green"]},
        },
        # HTML string values
        {
            "name": "HTML Strings",
            "scope": ["string.quoted.html"],
            "settings": {"foreground": p["fg"]},
        },
    ]
