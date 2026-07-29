import re
from src.doc.severity import Severity
from src.llm.schemas import LintIssue


HEADING_RE = re.compile(r'^#{1,6}\s+(.+)$', re.MULTILINE)

REQUIRED_SECTIONS = {
    "README": {"Overview", "Installation", "Usage", "API", "Contributing"},
    "RFC": {"Motivation", "Proposal", "Design", "Alternatives", "Drawbacks"},
    "DESIGN": {"Context", "Goals", "Design", "Implementation Plan"},
    "API": {"Overview", "Authentication", "Endpoints", "Errors", "Examples"},
}


def _detect_doc_type(headers: set[str]) -> str:
    upper = {h.upper() for h in headers}
    if "MOTIVATION" in upper or "PROPOSAL" in upper:
        return "RFC"
    if "CONTEXT" in upper or "GOALS" in upper:
        return "DESIGN"
    if "AUTHENTICATION" in upper or "ENDPOINTS" in upper:
        return "API"
    return "README"


def check(text: str) -> list[LintIssue]:
    issues: list[LintIssue] = []
    headers = set(HEADING_RE.findall(text))
    doc_type = _detect_doc_type(headers)
    required = REQUIRED_SECTIONS[doc_type]

    missing = required - headers
    for section in sorted(missing):
        issues.append(
            LintIssue(
                line=1,
                column=0,
                message=f"Missing required section: '{section}' for {doc_type} document.",
                severity=Severity.error,
                rule="structure",
            )
        )

    return issues
