import re
from fastapi import APIRouter
from pydantic import BaseModel

from src.llm.schemas import LintIssue, FixResult

router = APIRouter()


class FixRequest(BaseModel):
    text: str
    issue: LintIssue


def _apply_passive_fix(text: str, issue: LintIssue) -> str | None:
    lines = text.split("\n")
    if issue.line < 1 or issue.line > len(lines):
        return None

    line = lines[issue.line - 1]
    match = re.search(
        r'\b(is|are|was|were|been|being|be)\s+(\w+ed|written|built|shown|given|taken|made|done|set|run|put|got|brought|kept|meant|sent|found|known|held|led|seen|gone|begun|broken|chosen|driven|forgotten|hidden|spoken|torn|understood)\b',
        line,
        re.IGNORECASE,
    )
    if not match:
        return None

    verb = match.group(2)
    lines[issue.line - 1] = line[: match.start()] + verb + line[match.end():]
    return "\n".join(lines)


_RULE_FIXERS = {
    "passive-voice": _apply_passive_fix,
}


@router.post("/fix")
async def fix_endpoint(request: FixRequest) -> FixResult:
    text = request.text
    issue = request.issue

    if issue.fix and issue.fix.replacement:
        lines = text.split("\n")
        if 1 <= issue.line <= len(lines):
            line = lines[issue.line - 1]
            col = issue.column or 0
            lines[issue.line - 1] = line[:col] + issue.fix.replacement + line[col + 20:]
            fixed = "\n".join(lines)
            return FixResult(fixed_text=fixed, explanation=issue.fix.suggestion)

    fixer = _RULE_FIXERS.get(issue.rule)
    if fixer:
        result = fixer(text, issue)
        if result is not None:
            return FixResult(fixed_text=result, explanation=f"Fixed {issue.rule} issue")

    from src.llm.client import structured_extract
    from src.llm.schemas import FixResult as FixSchema

    result = await structured_extract(
        response_model=FixSchema,
        system_prompt="Fix the technical writing issue in the given text. Return the corrected text and an explanation.",
        user_message=f"Issue: {issue.message}\nRule: {issue.rule}\nLine {issue.line}: {text.split(chr(10))[issue.line - 1] if issue.line <= len(text.split(chr(10))) else ''}",
    )
    return FixResult(fixed_text=result.fixed_text, explanation=result.explanation)
