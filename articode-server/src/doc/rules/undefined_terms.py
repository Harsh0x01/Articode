from src.doc.severity import Severity
from src.llm.schemas import LintIssue


SYSTEM_PROMPT = """You are a technical writing linter specialized in detecting undefined terms.
Analyze the text for acronyms or specialized jargon that appear without being defined first.
A term is "defined" if it appears as "Full Name (ACRONYM)" earlier in the text.
Return a list of issues with the term name, line number, and suggested definition."""

USER_TEMPLATE = """Check this text for undefined terms:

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
