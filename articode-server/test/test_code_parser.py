from src.code.parser import parse_code
from src.code.extractor import extract_code_blocks, extract_function_signature
from src.code.languages import supported_languages


def test_parse_python():
    result = parse_code("x = 1\n", "python")
    assert result is not None
    assert result["type"] == "module"


def test_parse_javascript():
    result = parse_code("let x = 1;\n", "javascript")
    assert result is not None
    assert result["type"] == "program"


def test_parse_unknown_language():
    result = parse_code("x = 1", "brainfuck")
    assert result is None


def test_supported_languages():
    langs = supported_languages()
    assert "python" in langs
    assert "javascript" in langs


def test_extract_code_blocks():
    text = "Some text\n```python\nprint('hello')\n```\nmore text"
    blocks = extract_code_blocks(text)
    assert len(blocks) == 1
    assert blocks[0]["language"] == "python"
    assert "print('hello')" in blocks[0]["code"]


def test_extract_code_blocks_no_blocks():
    blocks = extract_code_blocks("Just plain text")
    assert blocks == []
