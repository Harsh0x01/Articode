import os
from jinja2 import Environment, FileSystemLoader, select_autoescape

_TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "files")
_env = Environment(
    loader=FileSystemLoader(_TEMPLATE_DIR),
    autoescape=select_autoescape(),
)


def render(template_name: str, context: dict) -> str:
    template = _env.get_template(template_name)
    return template.render(**context)


def available_templates() -> list[str]:
    files = os.listdir(_TEMPLATE_DIR)
    return sorted(f for f in files if f.endswith(".j2"))
