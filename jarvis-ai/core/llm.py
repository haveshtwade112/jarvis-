"""LLM client implementations."""

from __future__ import annotations

import logging
from typing import Any, Protocol

from core.memory import Message


class LLMClient(Protocol):
    """Protocol for pluggable LLM backends."""

    async def generate(self, prompt: str, history: list[Message], system_prompt: str) -> str:
        """Generate a response from the model."""


class OpenAILLMClient:
    """OpenAI chat completions client."""

    def __init__(self, api_key: str, model: str, logger: logging.Logger) -> None:
        try:
            from openai import AsyncOpenAI
        except ImportError as exc:  # pragma: no cover - dependency guard
            raise RuntimeError(
                "openai package is required for OpenAILLMClient. Install dependencies first."
            ) from exc

        self._client: Any = AsyncOpenAI(api_key=api_key)
        self._model = model
        self._logger = logger

    async def generate(self, prompt: str, history: list[Message], system_prompt: str) -> str:
        """Generate a response using OpenAI Chat Completions API."""

        messages: list[dict[str, str]] = [{"role": "system", "content": system_prompt}]
        messages.extend({"role": msg.role, "content": msg.content} for msg in history)
        messages.append({"role": "user", "content": prompt})

        self._logger.debug("Sending %d messages to OpenAI model %s", len(messages), self._model)
        response = await self._client.chat.completions.create(
            model=self._model,
            messages=messages,
            temperature=0.2,
        )
        return response.choices[0].message.content or ""


class StubLLMClient:
    """Local deterministic fallback for offline development/testing."""

    async def generate(self, prompt: str, history: list[Message], system_prompt: str) -> str:
        """Return a deterministic response without external API calls."""
        _ = history, system_prompt
        return f"[stub-response] {prompt}"
