import re
from src.doc.severity import Severity
from src.llm.schemas import LintIssue


PASSIVE_PATTERN = re.compile(
    r'\b(?:is|are|was|were|been|being|be)\s+(?:\w+ed|written|built|shown|given|taken|made|done|set|run|put|got|brought|kept|meant|sent|found|known|held|led|seen|gone|begun|broken|chosen|driven|forgotten|hidden|spoken|torn|understood)\b',
    re.IGNORECASE,
)


def check(text: str) -> list[LintIssue]:
    issues: list[LintIssue] = []
    lines = text.split("\n")

    for line_num, line in enumerate(lines, start=1):
        for match in PASSIVE_PATTERN.finditer(line):
            col = match.start()
            issues.append(
                LintIssue(
                    line=line_num,
                    column=col,
                    message=f"Passive voice: '{match.group()}'. Prefer active voice.",
                    severity=Severity.warning,
                    rule="passive-voice",
                )
            )

    return issues
