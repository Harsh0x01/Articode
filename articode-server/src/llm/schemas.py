from __future__ import annotations

from enum import Enum
from pydantic import BaseModel, Field


class Severity(str, Enum):
    error = "error"
    warning = "warning"
    hint = "hint"


class Rule(str, Enum):
    undefined_terms = "undefined-terms"
    passive_voice = "passive-voice"
    ambiguous_pronouns = "ambiguous-pronouns"
    sentence_length = "sentence-length"
    missing_examples = "missing-examples"
    code_accuracy = "code-accuracy"
    tone_consistency = "tone-consistency"
    missing_edge_cases = "missing-edge-cases"
    structure = "structure"
    undefined_variables = "undefined-variables"


class FixSuggestion(BaseModel):
    suggestion: str = Field(description="Human-readable explanation of the fix")
    replacement: str | None = Field(
        default=None, description="Replacement text to apply"
    )


class TextRange(BaseModel):
    start_line: int = Field(description="1-indexed start line")
    start_column: int = Field(description="0-indexed start column")
    end_line: int = Field(description="1-indexed end line")
    end_column: int = Field(description="0-indexed end column")


class LintIssue(BaseModel):
    line: int = Field(description="1-indexed line number")
    column: int = Field(description="0-indexed column offset")
    message: str = Field(description="Human-readable issue description")
    severity: Severity
    rule: Rule
    fix: FixSuggestion | None = None
    range: TextRange | None = None


class LintResult(BaseModel):
    issues: list[LintIssue]


class FixRequest(BaseModel):
    text: str
    issue: LintIssue


class FixResult(BaseModel):
    fixed_text: str
    explanation: str


class TemplateType(str, Enum):
    readme = "README"
    rfc = "RFC"
    design_doc = "DesignDoc"
    api_doc = "APIDoc"


class TemplateRequest(BaseModel):
    template_type: TemplateType
    context: dict[str, str | list[str]]


class TemplateResult(BaseModel):
    template: str
    sections: list[str]


class ChangelogRequest(BaseModel):
    repo_path: str
    from_tag: str | None = None
    to_tag: str | None = None


class ChangelogEntry(BaseModel):
    type: str
    message: str
    hash: str
    author: str | None = None
    date: str | None = None


class ChangelogResult(BaseModel):
    changelog: str
    entries: list[ChangelogEntry]


class CodeReflectRequest(BaseModel):
    code: str
    language: str
    doc_type: str = "function"


class CodeReflectResult(BaseModel):
    documentation: str


class EdgeCasesRequest(BaseModel):
    text: str
    code_context: str | None = None


class EdgeCasesResult(BaseModel):
    missing_cases: list[str]


class FeedbackRequest(BaseModel):
    issue_id: str
    rating: int = Field(ge=1, le=5)
    comment: str | None = None
