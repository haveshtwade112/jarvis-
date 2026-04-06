"""Tests for AssistantBrain behavior."""

import asyncio
import logging

from core.brain import AssistantBrain
from core.intent import IntentClassifier
from core.llm import StubLLMClient
from core.memory import ShortTermMemory


def test_brain_updates_memory_with_turn() -> None:
    brain = AssistantBrain(
        llm_client=StubLLMClient(),
        memory=ShortTermMemory(max_messages=10),
        intent_classifier=IntentClassifier(),
        logger=logging.getLogger("test"),
        system_prompt="test",
    )

    response = asyncio.run(brain.handle_text("hello"))
    assert "hello" in response

    history = brain.history()
    assert len(history) == 2
    assert history[0][0] == "user"
    assert history[1][0] == "assistant"
