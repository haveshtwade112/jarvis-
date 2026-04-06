"""Coordinator for intent, memory, and LLM response generation."""

from __future__ import annotations

import logging

from core.intent import IntentClassifier
from core.llm import LLMClient
from core.memory import ShortTermMemory


class AssistantBrain:
    """Primary orchestration component for text interactions."""

    def __init__(
        self,
        llm_client: LLMClient,
        memory: ShortTermMemory,
        intent_classifier: IntentClassifier,
        logger: logging.Logger,
        system_prompt: str,
    ) -> None:
        self._llm_client = llm_client
        self._memory = memory
        self._intent_classifier = intent_classifier
        self._logger = logger
        self._system_prompt = system_prompt

    async def handle_text(self, user_text: str) -> str:
        """Process user text and return assistant response."""

        intent = self._intent_classifier.classify(user_text)
        self._logger.info(
            "Intent classified: %s (confidence=%.2f)",
            intent.label,
            intent.confidence,
        )

        history = self._memory.get()
        response = await self._llm_client.generate(
            prompt=user_text,
            history=history,
            system_prompt=self._system_prompt,
        )

        self._memory.add("user", user_text)
        self._memory.add("assistant", response)
        return response

    def history(self) -> list[tuple[str, str]]:
        """Expose conversation history for diagnostics/testing."""

        return [(msg.role, msg.content) for msg in self._memory.get()]
