# Quiz Master AI

A simple quiz master tool that uses AI agents to generate questions from LLMs with configurable complexity and student age.

## Overview

- Generates quiz questions using modular AI agents and LLM integrations.
- Supports specifying question difficulty and target student age/grade.

## Project Structure

- `agent/` — agent orchestration and question generation logic.
- `llm/` — LLM integration code and helpers.
- `prompts/` — prompt templates and example prompts.

## Quickstart

1. Create a local `.env` file with any required API keys (this repo ignores `.env`).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. See `agent/generate_question.py` for an example of how to call the question-generation agent.

## TODO (high level)

- Evaluator agent: automatically grade or evaluate generated questions and sample answers.
- Cloud infra: add a database and hosted backend to store questions and results.
- UI: build a web interface to present quizzes and collect answers.
- CI/CD, secrets management, and deployment scripts.

## Security

- Do not commit secrets or `.env` to the repository. Rotate any keys that were exposed.

## Contributing

Contributions welcome — please open issues or pull requests describing proposed changes.

## License

MIT
