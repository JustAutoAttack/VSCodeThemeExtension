import os
import json
import importlib
import pkgutil
from palettes import Palette, cypher_dark, sakura_light
from base_tokens import tokens as base_tokens


class ThemeBuilder:
    def __init__(self, name: str, palette: Palette, output_filename: str):
        self.name = name
        self.p = palette
        self.output_filename = output_filename
        self.theme_data = self._initialize_base_structure()

    def _initialize_base_structure(self):
        p = self.p
        return {
            "name": self.name,
            "colors": {
                # Window / Workbench
                "focusBorder": p["bg_4"],
                "foreground": p["fg_1"],
                "widget.shadow": p["shadow"],
                "selection.background": p["bg_4"],
                "descriptionForeground": p["fg_2"],
                "errorForeground": p["danger"],
                # Editor
                "editor.background": p["bg_1"],
                "editor.foreground": p["fg_1"],
                "editorLineNumber.foreground": p["fg_3"],
                "editorLineNumber.activeForeground": p["accent"],
                "editorCursor.foreground": p["accent"],
                "editor.selectionBackground": p["bg_4"],
                "editor.lineHighlightBackground": f"{p['bg_4']}22",
                # SideBar & ActivityBar
                "sideBar.background": p["bg_2"],
                "sideBar.foreground": p["fg_1"],
                "sideBarSectionHeader.background": p["bg_2"],
                "activityBar.background": p["bg_2"],
                "activityBar.foreground": p["accent"],
                "activityBar.inactiveForeground": p["fg_3"],
                # Tabs & Title
                "titleBar.activeBackground": p["bg_2"],
                "titleBar.activeForeground": p["fg_1"],
                "tab.activeBackground": p["bg_1"],
                "tab.activeForeground": p["accent"],
                "tab.inactiveBackground": p["bg_2"],
                "tab.inactiveForeground": p["fg_3"],
                "tab.border": p["bg_1"],
                # Lists (File Explorer)
                "list.activeSelectionBackground": p["bg_4"],
                "list.activeSelectionForeground": p["fg_1"],
                "list.hoverBackground": f"{p['bg_4']}11",
                # Status Bar
                "statusBar.background": p["bg_2"],
                "statusBar.foreground": p["fg_2"],
                "statusBar.noFolderBackground": p["bg_2"],
                # Buttons
                "button.background": p["accent"],
                "button.foreground": p["bg_1"],
                "button.hoverBackground": p["secondary"],
            },
            "semanticHighlighting": True,
            "semanticTokenColors": {
                "selfParameter": {"foreground": p["warning"]},
                "function.builtin": {"foreground": p["warning"]},
            },
        }

    def _get_language_modules(self, package_name: str = "languages"):
        """Dynamically imports language-specific token logic."""
        modules = []
        try:
            package = importlib.import_module(package_name)
            for _, name, _ in pkgutil.iter_modules(package.__path__):
                modules.append(importlib.import_module(f"{package_name}.{name}"))
        except ImportError:
            pass  # Fallback if no language modules exist
        return modules

    def build(self):
        """Assembles the final JSON and writes to disk."""
        output_dir = os.path.join(os.path.dirname(__file__), "../themes")
        os.makedirs(output_dir, exist_ok=True)

        # Aggregate tokens
        token_colors = base_tokens(self.p)
        for lang in self._get_language_modules():
            if hasattr(lang, "tokens"):
                token_colors += lang.tokens(self.p)

        self.theme_data["tokenColors"] = token_colors

        output_path = os.path.join(output_dir, self.output_filename)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(self.theme_data, f, indent=4)

        print(f"[{self.name}] build complete: {output_path}")


# --- Execution ---

if __name__ == "__main__":
    themes = [
        ThemeBuilder("Cypher Dark", cypher_dark, "cypher_dark.json"),
        ThemeBuilder("Sakura Light", sakura_light, "sakura_light.json"),
    ]

    for theme in themes:
        theme.build()
