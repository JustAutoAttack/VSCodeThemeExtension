from typing import TypedDict


class Palette(TypedDict):
    # Common
    accent: str
    secondary: str
    success: str
    warning: str
    danger: str
    # Editor
    bg_1: str
    bg_2: str
    bg_3: str
    bg_4: str
    shadow: str
    fg_1: str
    fg_2: str
    fg_3: str
    # Tokens
    keyword: str
    entity: str
    func: str
    string: str
    attr: str
    var: str
    comment: str


cypher_dark: Palette = {
    # Common
    "accent": "#11c4d1",  # Button BG / Editor Line Number Active FG
    "secondary": "#ff007b",  # None
    "success": "#25C54D",  # None
    "warning": "#B99E00",  # Self Param / Built-in Function
    "danger": "#FC831F",  # None
    # Editor
    "bg_1": "#0a0f14",  # Editor BG / Button FG
    "bg_2": "#0d131a",  # Sidebar BG / Statusbar BG / Activitybar BG
    "bg_3": "#161b22",  # None
    "bg_4": "#00f0ff44",  # Focus Border / Selection BG
    "shadow": "#05070a",  # None
    "fg_1": "#FFFFFF",  # Editor FG
    "fg_2": "#7A7A7A",  # None
    "fg_3": "#263342",  # Editor Line Number FG
    # Tokens
    "keyword": "#4468AA",
    "entity": "#A141F5",
    "func": "#11c4d1",
    "string": "#FFFFFF",
    "attr": "#25C54D",
    "var": "#ff007b",
    "comment": "#6272a4",
}

sakura_light: Palette = {
    # Common
    "accent": "#FF80AB",
    "secondary": "#00ACC1",
    "success": "#81C784",
    "warning": "#FBC02D",
    "danger": "#E57373",
    # Editor
    "bg_1": "#FFF5F7",
    "bg_2": "#FCE4EC",
    "bg_3": "#F8BBD0",
    "bg_4": "#FF80AB33",
    "shadow": "#00000011",
    "fg_1": "#4A3135",
    "fg_2": "#880E4F",
    "fg_3": "#F48FB1",
    # Tokens
    "keyword": "#5C6BC0",
    "entity": "#9575CD",
    "func": "#00ACC1",
    "string": "#4A3135",
    "attr": "#81C784",
    "var": "#FF80AB",
    "comment": "#A1887F",
}
