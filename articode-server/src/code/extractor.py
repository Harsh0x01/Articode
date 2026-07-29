import re
from src.code.languages import get_parser


CODE_BLOCK_RE = re.compile(
    r"```(\w+)?\n(.*?)```", re.DOTALL
)


def extract_code_blocks(text: str) -> list[dict]:
    blocks = []
    for match in CODE_BLOCK_RE.finditer(text):
        lang = match.group(1) or "unknown"
        code = match.group(2).strip()
        if code:
            blocks.append({"language": lang, "code": code})
    return blocks


def extract_function_signature(code: str, language: str) -> str | None:
    parser = get_parser(language)
    if not parser:
        return None

    tree = parser.parse(code.encode("utf-8"))
    return _find_function_signature(tree.root_node, code)


def _find_function_signature(node: "tree_sitter.Node", source: str) -> str | None:
    if node.type in ("function_definition", "function_declaration"):
        return source[node.start_byte : node.end_byte]

    for child in node.children:
        result = _find_function_signature(child, source)
        if result:
            return result

    return None
