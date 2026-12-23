# Build an AI Agent from scratch

[manning](https://www.manning.com/books/build-an-ai-agent-from-scratch)

## Setup

`scratch_agents` is installed as an editable package in this folder's own uv environment, so source edits take effect immediately.

```bash
cd manning-build-an-ai-agent-from-scratch
uv sync
```

## Run

API keys are read from `.env` at the repo root (`OPENAI_API_KEY`; `TAVILY_API_KEY` for web search, `E2B_API_KEY` for code execution).

```bash
uv run --env-file ../.env python your_script.py
```

```python
import asyncio

from scratch_agents import Agent, LlmClient
from scratch_agents.tools import FunctionTool, calculator

agent = Agent(model=LlmClient(model="gpt-5.5"), tools=[FunctionTool(calculator)])
result = asyncio.run(agent.run("What is 12 * 34?"))
print(result.output)
```

`mcp` is pinned below 2 because the source uses the 1.x API (`inputSchema`).

## Credits

`scratch_agents/` comes from the book's companion repository, [shangrilar/ai-agent-from-scratch](https://github.com/shangrilar/ai-agent-from-scratch), Copyright (c) 2025 Jungjun Hur, under the [MIT License](./scratch_agents/LICENSE).
