"""Entry point for JARVIS Phase 1 text assistant."""

from __future__ import annotations

import asyncio

from config import load_settings
from core.brain import AssistantBrain
from core.intent import IntentClassifier
from core.llm import OpenAILLMClient, StubLLMClient
from core.memory import ShortTermMemory
from utils.logger import configure_logger


async def run() -> None:
    """Run the interactive CLI assistant."""

    settings = load_settings()
    logger = configure_logger(settings.app_name, settings.log_level, settings.log_file)

    if settings.llm_provider == "openai":
        if not settings.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required when LLM_PROVIDER=openai")
        llm_client = OpenAILLMClient(
            api_key=settings.openai_api_key,
            model=settings.openai_model,
            logger=logger,
        )
    elif settings.llm_provider == "stub":
        llm_client = StubLLMClient()
    else:
        raise ValueError(f"Unsupported LLM_PROVIDER: {settings.llm_provider}")

    brain = AssistantBrain(
        llm_client=llm_client,
        memory=ShortTermMemory(max_messages=settings.history_window),
        intent_classifier=IntentClassifier(),
        logger=logger,
        system_prompt=settings.system_prompt,
    )

    logger.info("JARVIS started with provider=%s", settings.llm_provider)
    print("JARVIS (Phase 1) is running. Type 'exit' to quit.")

    while True:
        user_input = input("You> ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Shutting down.")
            break
        if not user_input:
            continue

        try:
            response = await brain.handle_text(user_input)
            print(f"JARVIS> {response}")
        except Exception as exc:  # broad catch to keep loop alive
            logger.exception("Error handling user input: %s", exc)
            print("JARVIS> I encountered an internal error. Check logs.")


if __name__ == "__main__":
    asyncio.run(run())
