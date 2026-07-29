from tree_sitter import Language, Parser
import tree_sitter_python
import tree_sitter_javascript


_LANGUAGES: dict[str, Language] = {}
_PARSERS: dict[str, Parser] = {}


def _init():
    if _LANGUAGES:
        return
    _LANGUAGES["python"] = Language(tree_sitter_python.language())
    _LANGUAGES["javascript"] = Language(tree_sitter_javascript.language())
    _LANGUAGES["typescript"] = Language(tree_sitter_javascript.language())
    _LANGUAGES["js"] = _LANGUAGES["javascript"]
    _LANGUAGES["ts"] = _LANGUAGES["typescript"]
    _LANGUAGES["py"] = _LANGUAGES["python"]

    for name, lang in _LANGUAGES.items():
        p = Parser(lang)
        _PARSERS[name] = p


def get_parser(language: str) -> Parser | None:
    _init()
    return _PARSERS.get(language.lower())


def supported_languages() -> list[str]:
    _init()
    return list(_LANGUAGES.keys())
