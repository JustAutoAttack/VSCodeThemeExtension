def tokens(p):
    return [
        {
            "name": "MD Headers",
            "scope": ["markup.heading.markdown"],
            "settings": {"foreground": p["purple"]},
        },
        {
            "name": "MD Bold/Italic",
            "scope": ["markup.bold.markdown", "markup.italic.markdown"],
            "settings": {"foreground": p["pink"]},
        },
        {
            "name": "MD Links",
            "scope": ["markup.underline.link.markdown"],
            "settings": {"foreground": p["cyan"]},
        },
        {
            "name": "MD Code Blocks",
            "scope": ["markup.fenced_code.block.markdown"],
            "settings": {"foreground": p["fg"]},
        },
    ]
