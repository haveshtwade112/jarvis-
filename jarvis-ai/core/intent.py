"""Intent analysis module for request routing."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class IntentResult:
    """Intent classification output."""

    label: str
    confidence: float


class IntentClassifier:
    """Simple deterministic intent classifier for early phases."""

    def classify(self, text: str) -> IntentResult:
        """Classify user input by keyword matching.

        This lightweight approach is intentionally simple for Phase 1 and can
        be replaced with model-based classification in later phases.
        """

        normalized = text.lower()
        if any(word in normalized for word in ("search", "find", "lookup")):
            return IntentResult(label="information_request", confidence=0.7)
        if any(word in normalized for word in ("run", "open", "execute")):
            return IntentResult(label="automation_request", confidence=0.65)
        return IntentResult(label="general_chat", confidence=0.6)
