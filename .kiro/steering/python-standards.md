---
inclusion: always
---

# Python Project Standards

## Code Style
- Use type hints on all function signatures
- Follow PEP 8 naming conventions (snake_case for functions/variables, PascalCase for classes)
- Use dataclasses or Pydantic models for structured data
- Prefer Enum over raw strings for fixed sets of values

## Documentation
- All modules must have a module-level docstring
- All public classes and functions must have docstrings
- Use Google-style docstring format

## Error Handling
- Raise ValueError for invalid arguments
- Never use bare `except:` — always catch specific exceptions

## Testing
- Use pytest for all tests
- Test files go in `tests/` and are named `test_*.py`
- Aim for at least one test per public method
