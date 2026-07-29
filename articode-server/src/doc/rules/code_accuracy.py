from src.doc.severity import Severity
from src.llm.schemas import LintIssue
from src.code.extractor import extract_code_blocks


SYSTEM_PROMPT = """You are a technical writing linter specialized in code-doc accuracy.
Compare the documentation text with the code examples provided.
Flag mismatches in: return types, async/sync, parameter names, error handling, side effects.
If the doc says something about the code that doesn't match, report it."""

USER_TEMPLATE = """Documentation text:
{doc_text}

Code blocks found:
{code_blocks}"""

RAG_TEMPLATE = """

Relevant context from similar documents:
{context}"""


async def check(text: str, context: str = "") -> list[LintIssue]:
    blocks = extract_code_blocks(text)
    if not blocks:
        return []

    from src.llm.client import structured_extract
    from src.llm.schemas import LintResult

    code_summary = "\n---\n".join(
        f"```{b['language']}\n{b['code'][:500]}\n```" for b in blocks
    )

    user_message = USER_TEMPLATE.format(doc_text=text[:2000], code_blocks=code_summary)
    if context:
        user_message += RAG_TEMPLATE.format(context=context)

    result = await structured_extract(
        response_model=LintResult,
        system_prompt=SYSTEM_PROMPT,
        user_message=user_message,
    )
    return result.issues
