import re
from src.doc.severity import Severity
from src.llm.schemas import LintIssue


MAX_WORDS = 40

SENTENCE_SPLIT = re.compile(r'(?<=[.!?])\s+')


def check(text: str) -> list[LintIssue]:
    issues: list[LintIssue] = []
    lines = text.split("\n")

    for line_num, line in enumerate(lines, start=1):
        sentences = SENTENCE_SPLIT.split(line.strip())
        for sentence in sentences:
            words = sentence.split()
            if len(words) > MAX_WORDS:
                issues.append(
                    LintIssue(
                        line=line_num,
                        column=0,
                        message=f"Sentence is {len(words)} words. Consider splitting into shorter sentences (max {MAX_WORDS}).",
                        severity=Severity.hint,
                        rule="sentence-length",
                    )
                )

    return issues
