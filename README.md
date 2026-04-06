# JARVIS AI Assistant

Production-realistic Python assistant scaffold with modular architecture.

## Phase 1 (implemented)
- Text input/output CLI loop
- LLM abstraction with OpenAI backend and local stub backend
- Intent classification module (lightweight deterministic classifier)
- Short-term conversation memory
- Structured logging (console + rotating file)
- Environment variable configuration (`.env`)

## Project layout

```text
jarvis-ai/
├── main.py
├── config.py
├── requirements.txt
├── .env
├── core/
│   ├── brain.py
│   ├── llm.py
│   ├── memory.py
│   ├── intent.py
├── voice/
│   ├── stt.py
│   ├── tts.py
├── automation/
│   ├── system.py
│   ├── web.py
├── utils/
│   ├── logger.py
└── tests/
```

## Run

```bash
cd jarvis-ai
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Set `LLM_PROVIDER=openai` and `OPENAI_API_KEY=...` in `.env` to use OpenAI.
