# Lab Quick Start Guide

## Running Experiments

All experiments are in `lab/experiments/`. Run them with:

```bash
# Activate the virtual environment (created by make sync)
source .venv/bin/activate

# Run an experiment
uv run python lab/experiments/01_hello_world.py
uv run python lab/experiments/02_function_tools.py
uv run python lab/experiments/03_handoffs.py
uv run python lab/experiments/04_sessions.py
```

Or without activating venv:
```bash
uv run python lab/experiments/01_hello_world.py
```

## Prerequisites

1. **OpenAI API Key** must be set:
   ```bash
   export OPENAI_API_KEY="your-api-key"
   ```

   Add to your `~/.zshrc` or `~/.bashrc` to make it permanent:
   ```bash
   echo 'export OPENAI_API_KEY="your-api-key"' >> ~/.zshrc
   source ~/.zshrc
   ```

2. **Dependencies installed**:
   ```bash
   make sync
   ```

## Experiment Overview

| Experiment | Topic | Key Learning |
|------------|-------|--------------|
| 01_hello_world.py | Basic Agent | Agent creation, Runner.run_sync() |
| 02_function_tools.py | Tools | @function_tool, tool calling |
| 03_handoffs.py | Handoffs | Agent transfer, specialization |
| 04_sessions.py | Memory | SQLiteSession, conversation history |

## Creating New Experiments

1. Create file in `lab/experiments/`:
   ```bash
   touch lab/experiments/05_my_experiment.py
   ```

2. Use this template:
   ```python
   """
   Lab Experiment XX: Title

   Purpose: What you're learning
   Learning goals:
   - Goal 1
   - Goal 2
   """

   from agents import Agent, Runner

   # Your experiment code here

   if __name__ == "__main__":
       # Run your experiment
       pass
   ```

3. Run it:
   ```bash
   uv run python lab/experiments/05_my_experiment.py
   ```

## Useful Commands

```bash
# Run tests on the SDK
make tests

# Type check
make mypy

# Lint code
make lint

# Format code
make format

# Build documentation
make build-docs

# Sync with upstream OpenAI repo
git fetch upstream
git merge upstream/main
```

## Exploring the Codebase

### Key Directories
- `src/agents/` - SDK source code
- `examples/` - Official examples
- `tests/` - Test suite (great for learning)
- `docs/` - Documentation source

### Important Files
- `src/agents/agent.py` - Agent class
- `src/agents/run.py` - Runner and agent loop
- `src/agents/tools.py` - Tool utilities
- `src/agents/memory/` - Session implementation

## Troubleshooting

### "No module named 'agents'"
Run `make sync` to install the package in development mode.

### API Key Issues
Ensure `OPENAI_API_KEY` is set:
```bash
echo $OPENAI_API_KEY
```

### Import Errors
Make sure you're in the repo root and using `uv run`:
```bash
cd /Users/hai/hub/big/openai/openai-agents-python
uv run python lab/experiments/01_hello_world.py
```

## Next Steps

1. ✅ Run `lab/experiments/01_hello_world.py`
2. Work through experiments 02-04
3. Explore `examples/` directory
4. Read `lab/docs/2025-11-18-learning-plan-15-10.md`
5. Create your own experiments

## Resources

- **Docs**: https://openai.github.io/openai-agents-python/
- **Examples**: `examples/` directory
- **Learning Plan**: `lab/docs/2025-11-18-learning-plan-15-10.md`
- **Source Code**: `src/agents/`
