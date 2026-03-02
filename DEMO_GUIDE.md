# Strands Agent Demo — Walkthrough

## 1. Steering (Auto-loaded Project Standards)

Open any chat — the `python-standards.md` steering file is automatically included.
It enforces type hints, docstrings, PEP 8, and proper error handling.

## 2. Hooks (Automated Agent Actions)

Hooks are configured in `.kiro/hooks/`:

- **Lint on Save** — runs `ruff check src/` whenever a `.py` file is saved
- **Review Write Operations** — agent reviews code against standards before writing
- **Run Tests After Task** — runs `pytest` after completing a spec task

## 3. Running the Agent

```bash
export AWS_BEDROCK_API_KEY=your_bedrock_api_key
python src/agent_example.py
```

The agent demonstrates:
- Custom tool definitions with `@tool` decorator
- Automatic tool selection by the model
- Multi-turn conversation with context retention

## 4. MCP Integration (GitHub)

The GitHub MCP server is connected for project management:
- List/create issues
- Create pull requests
- Search repositories

## 5. Powers (Strands SDK)

The Strands power provides documentation search and guides for building agents.
Activate it by mentioning agent-related topics in chat.
