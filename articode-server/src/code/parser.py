from __future__ import annotations

from src.code.languages import get_parser


def parse_code(code: str, language: str) -> dict | None:
    parser = get_parser(language)
    if not parser:
        return None

    tree = parser.parse(code.encode("utf-8"))
    return _node_to_dict(tree.root_node, code)


def _node_to_dict(node: "tree_sitter.Node", source: str) -> dict:
    result = {
        "type": node.type,
        "start": (node.start_point[0], node.start_point[1]),
        "end": (node.end_point[0], node.end_point[1]),
        "text": source[node.start_byte : node.end_byte],
    }

    children = []
    for child in node.children:
        children.append(_node_to_dict(child, source))

    if children:
        result["children"] = children

    return result
