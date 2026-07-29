from __future__ import annotations

from typing import Any

import litellm
import instructor
from litellm import acompletion
from pydantic import BaseModel

from src.config import settings


LITELLM_PROVIDER_MAP: dict[str, str] = {
    "ollama": "ollama",
    "openai": "openai",
    "anthropic": "anthropic",
    "litellm": "openai",
}


def _resolve_model() -> str:
    provider = settings.model
    if provider == "ollama":
        return f"ollama/{settings.ollama_model}"
    if provider == "openai":
        return "gpt-4"
    if provider == "anthropic":
        return "claude-3-5-sonnet-20241022"
    return settings.litellm_model


def _resolve_api_key() -> str | None:
    provider = settings.model
    if provider == "openai":
        return settings.openai_api_key or None
    if provider == "anthropic":
        return settings.anthropic_api_key or None
    return None


def _get_client() -> instructor.AsyncInstructor:
    model = _resolve_model()
    api_key = _resolve_api_key()

    litellm.drop_params = True

    mode = instructor.Mode.JSON if settings.model == "ollama" else instructor.Mode.TOOLS
    client = instructor.from_litellm(acompletion, mode=mode)
    return client


async def structured_extract(
    response_model: type[BaseModel],
    system_prompt: str,
    user_message: str,
    **kwargs: Any,
) -> BaseModel:
    client = _get_client()
    model = _resolve_model()
    api_key = _resolve_api_key()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message},
    ]

    completion_kwargs: dict[str, Any] = {
        "model": model,
        "messages": messages,
        "response_model": response_model,
        "max_retries": 2,
    }

    if api_key:
        if settings.model == "openai":
            completion_kwargs["api_key"] = api_key
        elif settings.model == "anthropic":
            completion_kwargs["api_key"] = api_key

    completion_kwargs.update(kwargs)

    try:
        result = await client.chat.completions.create(**completion_kwargs)
        return result
    except Exception as e:
        msg = str(e)
        raise RuntimeError(f"LLM call failed: {msg}") from e


async def simple_generate(
    system_prompt: str,
    user_message: str,
    **kwargs: Any,
) -> str:
    model = _resolve_model()
    api_key = _resolve_api_key()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message},
    ]

    completion_kwargs: dict[str, Any] = {
        "model": model,
        "messages": messages,
    }

    if api_key:
        if settings.model == "openai":
            completion_kwargs["api_key"] = api_key
        elif settings.model == "anthropic":
            completion_kwargs["api_key"] = api_key

    completion_kwargs.update(kwargs)

    try:
        resp = await acompletion(**completion_kwargs)
        return resp.choices[0].message.content or ""
    except Exception as e:
        msg = str(e)
        raise RuntimeError(f"LLM call failed: {msg}") from e
