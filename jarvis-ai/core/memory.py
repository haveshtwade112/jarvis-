"""Short-term conversation memory for JARVIS Phase 1."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass


@dataclass(slots=True)
class Message:
    """Conversation message entry."""

    role: str
    content: str


class ShortTermMemory:
    """Ring-buffer memory for recent turns."""

    def __init__(self, max_messages: int = 10) -> None:
        self._messages: deque[Message] = deque(maxlen=max_messages)

    def add(self, role: str, content: str) -> None:
        """Append a message to memory."""
        self._messages.append(Message(role=role, content=content))

    def get(self) -> list[Message]:
        """Return all stored messages in chronological order."""
        return list(self._messages)

    def clear(self) -> None:
        """Clear memory buffer."""
        self._messages.clear()
