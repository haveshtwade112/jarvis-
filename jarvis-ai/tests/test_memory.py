"""Tests for short-term memory."""

from core.memory import ShortTermMemory


def test_short_term_memory_respects_window() -> None:
    memory = ShortTermMemory(max_messages=2)
    memory.add("user", "first")
    memory.add("assistant", "second")
    memory.add("user", "third")

    messages = memory.get()
    assert len(messages) == 2
    assert messages[0].content == "second"
    assert messages[1].content == "third"
