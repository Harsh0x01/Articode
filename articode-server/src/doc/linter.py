"""Orchestrates all lint rules — rule-based and AI-based."""

from src.doc.rules import (
    passive_voice,
    sentence_length,
    structure,
    undefined_terms,
    ambiguous_pronouns,
    code_accuracy,
)
from src.llm.schemas import LintIssue


RULE_BASED = [
    ("passive-voice", passive_voice.check),
    ("sentence-length", sentence_length.check),
    ("structure", structure.check),
]

AI_BASED = [
    ("undefined-terms", undefined_terms.check),
    ("ambiguous-pronouns", ambiguous_pronouns.check),
    ("code-accuracy", code_accuracy.check),
]


async def lint_text(text: str, use_ai: bool = True) -> list[LintIssue]:
    all_issues: list[LintIssue] = []

    for name, check_fn in RULE_BASED:
        try:
            issues = check_fn(text)
            all_issues.extend(issues)
        except Exception as e:
            all_issues.append(
                LintIssue(
                    line=0,
                    column=0,
                    message=f"Rule '{name}' failed: {e}",
                    severity="hint",
                    rule="internal",
                )
            )

    if use_ai:
        from src.doc.rag_context import format_rag_context

        rag_context = format_rag_context(text)

        for name, check_fn in AI_BASED:
            try:
                issues = await check_fn(text, context=rag_context)
                all_issues.extend(issues)
            except Exception as e:
                all_issues.append(
                    LintIssue(
                        line=0,
                        column=0,
                        message=f"AI rule '{name}' failed: {e}",
                        severity="hint",
                        rule="internal",
                    )
                )

    all_issues.sort(key=lambda i: (i.line, i.column))
    return all_issues
