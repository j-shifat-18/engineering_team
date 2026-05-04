# Engineering Team — AI-Powered Code Generation Crew

An autonomous multi-agent system built with [CrewAI](https://docs.crewai.com) that takes high-level software requirements and produces a fully working Python module, a Gradio UI, and a unit test suite — all without human intervention.

---

## Overview

Engineering Team simulates a real software development workflow by orchestrating four specialized AI agents in sequence:

1. **Engineering Lead** — Translates requirements into a detailed technical design
2. **Backend Engineer** — Implements the design as a clean, self-contained Python module
3. **Frontend Engineer** — Builds a Gradio UI to demonstrate the backend
4. **Test Engineer** — Writes a comprehensive unit test suite for the backend

Each agent hands its output to the next, mirroring how a real engineering team collaborates from design through delivery.

---

## Example Use Case

The default configuration in `main.py` builds an **account management system for a trading simulation platform** with the following capabilities:

- Create user accounts and manage deposits/withdrawals
- Record share buy/sell transactions with quantity tracking
- Calculate portfolio value and profit/loss in real time
- Report current holdings and full transaction history
- Enforce business rules (no overdrafts, no overselling, no buying beyond balance)
- Integrate with a `get_share_price(symbol)` function (test implementation included for `AAPL`, `TSLA`, `GOOGL`)

The crew produces three output files:
| File | Description |
|------|-------------|
| `output/accounts.py` | The backend Python module |
| `output/app.py` | A Gradio UI to interact with the backend |
| `output/test_accounts.py` | Unit tests for the backend |
| `output/accounts.py_design.md` | The engineering lead's design document |

---

## Project Structure

```
engineering_team/
├── src/engineering_team/
│   ├── config/
│   │   ├── agents.yaml       # Agent roles, goals, and backstories
│   │   └── tasks.yaml        # Task descriptions and output targets
│   ├── tools/
│   │   └── custom_tool.py    # Scaffold for adding custom tools
│   ├── crew.py               # Crew assembly and agent/task wiring
│   └── main.py               # Entry point — define your requirements here
├── knowledge/
│   └── user_preference.txt   # Optional user context
├── output/                   # Generated files land here
├── .env                      # API keys and model config
└── pyproject.toml
```

---

## Prerequisites

- Python `>=3.10, <3.14`
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — fast Python package manager
- [Docker](https://www.docker.com/get-started/) — required for safe code execution by the backend and test agents
- An OpenAI API key

---

## Setup

**1. Clone the repository**

```bash
git clone <your-repo-url>
cd engineering_team
```

**2. Install dependencies**

```bash
uv sync
```

**3. Configure environment variables**

Copy `.env.example` to `.env` (or edit `.env` directly) and add your API key:

```env
OPENAI_API_KEY=your-openai-api-key-here
MODEL=gpt-4o-mini
```

---

## Running the Crew

```bash
crewai run
```

Or using the project script directly:

```bash
uv run engineering_team
```

The crew will execute sequentially — design → backend → frontend → tests — and write all output files to the `output/` directory.

---

## Customizing the Requirements

Open `src/engineering_team/main.py` and update the `requirements`, `module_name`, and `class_name` variables:

```python
requirements = """
Your high-level requirements here.
Describe what the system should do, what rules it must enforce,
and any external functions or APIs it has access to.
"""
module_name = "my_module.py"
class_name = "MyClass"
```

Re-run `crewai run` and the crew will generate a fresh implementation tailored to your requirements.

---

## Agents

### Engineering Lead
- **LLM**: `gpt-4o-mini`
- **Responsibility**: Reads the raw requirements and produces a structured markdown design document outlining all classes, methods, and their signatures.

### Backend Engineer
- **LLM**: `gpt-4o-mini`
- **Code execution**: Enabled (Docker sandbox, `safe` mode)
- **Responsibility**: Implements the design as a single, self-contained Python module. Receives the design document as context.

### Frontend Engineer
- **LLM**: `gpt-4o-mini`
- **Responsibility**: Writes a minimal Gradio UI (`app.py`) that imports and demonstrates the backend class. Designed to run as-is alongside the backend module.

### Test Engineer
- **LLM**: `gpt-4o-mini`
- **Code execution**: Enabled (Docker sandbox, `safe` mode)
- **Responsibility**: Writes a `test_<module_name>` unit test file covering the backend module's functionality.

---

## Output

After a successful run, the `output/` directory will contain:

```
output/
├── accounts.py_design.md   # Technical design from the Engineering Lead
├── accounts.py             # Backend implementation
├── app.py                  # Gradio UI
└── test_accounts.py        # Unit tests
```

To run the generated Gradio app:

```bash
cd output
pip install gradio   # if not already installed
python app.py
```

To run the generated tests:

```bash
cd output
python -m pytest test_accounts.py
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Agent framework | [CrewAI](https://docs.crewai.com) `1.14.3` |
| LLM provider | OpenAI (`gpt-4o-mini`) |
| Frontend generation | [Gradio](https://www.gradio.app) `>=6.13.0` |
| Package management | [uv](https://docs.astral.sh/uv) |
| Code execution sandbox | Docker |

---

## Development

### Reset agent memories

```bash
crewai reset-memories -a
```

### Test crew performance across multiple iterations

```bash
crewai test -n 3 -m gpt-4o-mini
```

### Replay from a specific task

```bash
crewai replay -t <task_id>
```

---

## Extending the Crew

**Add a new agent**: Define it in `config/agents.yaml`, add a corresponding `@agent` method in `crew.py`, and wire it to a task.

**Add a new task**: Define it in `config/tasks.yaml` with a `context` list pointing to its dependencies, then add a `@task` method in `crew.py`.

**Add a custom tool**: Implement a `BaseTool` subclass in `src/engineering_team/tools/custom_tool.py` and pass it to the relevant agent's `tools` list in `crew.py`.

---

## License

This project is personal and not licensed for redistribution. Feel free to use it as inspiration for your own AI personal assistant.
