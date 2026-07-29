from src.llm.schemas import Severity


def from_string(value: str) -> Severity:
    try:
        return Severity(value.lower())
    except ValueError:
        return Severity.warning
