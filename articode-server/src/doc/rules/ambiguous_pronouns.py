from src.doc.severity import Severity
from src.llm.schemas import LintIssue


SYSTEM_PROMPT = """You are a technical writing linter specialized in detecting ambiguous pronoun references.
Analyze the text for pronouns like "this", "it", "they", "these", "those" that lack a clear, specific antecedent.
Flag sentences where the reader would have to guess what the pronoun refers to.
Return issues with the exact text, line number, and a suggestion to clarify."""

USER_TEMPLATE = """Check this text for ambiguous pronoun references:

{text}"""

RAG_TEMPLATE = """

Relevant context from similar documents:
{context}"""


async def check(text: str, context: str = "") -> list[LintIssue]:
    from src.llm.client import structured_extract
    from src.llm.schemas import LintResult

    user_message = USER_TEMPLATE.format(text=text)
    if context:
        user_message += RAG_TEMPLATE.format(context=context)

    result = await structured_extract(
        response_model=LintResult,
        system_prompt=SYSTEM_PROMPT,
        user_message=user_message,
    )
    return result.issues
