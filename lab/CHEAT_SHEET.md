# OpenAI Agents SDK - Lab Cheat Sheet

## Common Import Patterns

```python
# Basic imports
from agents import Agent, Runner

# Function tools
from agents import function_tool

# Sessions
from agents import SQLiteSession

# Async
import asyncio

# Type hints (optional but recommended)
from typing import List, Dict
```

## Agent Creation Patterns

### Basic Agent
```python
agent = Agent(
    name="MyAgent",
    instructions="You are a helpful assistant."
)
```

### Agent with Tools
```python
@function_tool
def my_tool(param: str) -> str:
    """Tool description."""
    return f"Result: {param}"

agent = Agent(
    name="ToolAgent",
    instructions="Use tools when needed.",
    tools=[my_tool]
)
```

### Agent with Handoffs
```python
specialist_agent = Agent(
    name="Specialist",
    instructions="I handle specialized tasks."
)

triage_agent = Agent(
    name="Triage",
    instructions="Route to specialist when needed.",
    handoffs=[specialist_agent]
)
```

### Agent with Structured Output
```python
from pydantic import BaseModel

class OutputFormat(BaseModel):
    summary: str
    confidence: float

agent = Agent(
    name="StructuredAgent",
    instructions="Provide structured output.",
    output_type=OutputFormat
)
```

## Running Agents

### Synchronous
```python
result = Runner.run_sync(agent, "Your query here")
print(result.final_output)
```

### Asynchronous
```python
async def main():
    result = await Runner.run(agent, "Your query here")
    print(result.final_output)

asyncio.run(main())
```

### With Session Memory
```python
session = SQLiteSession("user_id", "database.db")

async def main():
    result = await Runner.run(
        agent,
        "Your query",
        session=session
    )
    print(result.final_output)

asyncio.run(main())
```

### With Max Turns
```python
result = await Runner.run(
    agent,
    "Your query",
    max_turns=5  # Limit iterations
)
```

## Function Tool Patterns

### Simple Tool
```python
@function_tool
def get_weather(city: str) -> str:
    """Get weather for a city."""
    return f"Weather in {city}: sunny"
```

### Tool with Multiple Parameters
```python
@function_tool
def calculate(x: float, y: float, operation: str) -> float:
    """Perform calculation on two numbers."""
    if operation == "add":
        return x + y
    elif operation == "multiply":
        return x * y
    return 0.0
```

### Tool with Complex Return Type
```python
from typing import Dict

@function_tool
def get_user_info(user_id: str) -> Dict[str, str]:
    """Get user information."""
    return {
        "id": user_id,
        "name": "John Doe",
        "status": "active"
    }
```

### Async Tool
```python
import asyncio

@function_tool
async def async_api_call(query: str) -> str:
    """Make async API call."""
    await asyncio.sleep(1)  # Simulate API call
    return f"Result for {query}"
```

## Session Patterns

### SQLite Session
```python
from agents import SQLiteSession

# Default database location
session = SQLiteSession("session_id")

# Custom database location
session = SQLiteSession("session_id", "path/to/db.db")

# In-memory (temporary)
session = SQLiteSession("session_id", ":memory:")
```

### Redis Session (requires redis package)
```python
from agents.extensions.memory import RedisSession

session = RedisSession.from_url(
    "session_id",
    url="redis://localhost:6379/0"
)
```

### Custom Session
```python
from agents.memory import Session
from typing import List

class MySession:
    async def get_items(self, limit: int | None = None) -> List[dict]:
        # Return conversation history
        pass

    async def add_items(self, items: List[dict]) -> None:
        # Store new items
        pass

    async def pop_item(self) -> dict | None:
        # Remove last item
        pass

    async def clear_session(self) -> None:
        # Clear all items
        pass
```

## Result Object

```python
result = await Runner.run(agent, "query")

# Access final output
print(result.final_output)

# Access the agent that produced result
print(result.agent.name)

# Access full conversation history
for item in result.to_input_list():
    print(item)

# Check if handoff occurred
if result.agent != original_agent:
    print("Agent handed off!")
```

## Common Patterns

### Multi-turn Conversation
```python
session = SQLiteSession("user_123")

# Turn 1
result1 = await Runner.run(agent, "My name is Alice", session=session)

# Turn 2 (remembers Alice)
result2 = await Runner.run(agent, "What's my name?", session=session)
```

### Agent Workflow (Sequential)
```python
# Step 1: Analyze
analysis_agent = Agent(name="Analyzer", instructions="Analyze input")
result1 = await Runner.run(analysis_agent, "Data here")

# Step 2: Process based on analysis
processor_agent = Agent(name="Processor", instructions="Process")
result2 = await Runner.run(processor_agent, f"Process: {result1.final_output}")
```

### Parallel Agent Calls
```python
import asyncio

async def run_multiple_agents():
    results = await asyncio.gather(
        Runner.run(agent1, "Task 1"),
        Runner.run(agent2, "Task 2"),
        Runner.run(agent3, "Task 3")
    )
    return results
```

### Conditional Handoffs
```python
routing_agent = Agent(
    name="Router",
    instructions="""
    Route to:
    - TechnicalAgent for technical questions
    - BusinessAgent for business questions
    """,
    handoffs=[technical_agent, business_agent]
)
```

## Error Handling

```python
try:
    result = await Runner.run(agent, "query")
    print(result.final_output)
except Exception as e:
    print(f"Error: {e}")
```

## Debugging Tips

### Enable Verbose Logging
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Inspect Result History
```python
result = await Runner.run(agent, "query")
for item in result.to_input_list():
    print(f"Role: {item.get('role')}")
    print(f"Content: {item.get('content')}")
```

### Print Tool Calls
```python
result = await Runner.run(agent, "query")
for item in result.to_input_list():
    if item.get("tool_calls"):
        print(f"Tool calls: {item['tool_calls']}")
```

## Environment Variables

```bash
# Required
export OPENAI_API_KEY="your-key"

# Optional
export OPENAI_MODEL="gpt-4"  # Default model
```

## Testing Your Code

```bash
# Run your experiment
uv run python lab/experiments/my_experiment.py

# Run with Python directly (if venv activated)
python lab/experiments/my_experiment.py

# Run specific test from SDK
uv run pytest tests/test_specific.py -v

# Run with debugging
uv run python -m pdb lab/experiments/my_experiment.py
```

## File Naming Conventions

### Experiments
```
lab/experiments/
├── 01_hello_world.py           # Numbered for order
├── 02_function_tools.py
├── 03_handoffs.py
└── my_custom_experiment.py     # Named by topic
```

### Documentation
```
lab/docs/
├── 2025-11-18-topic-15-30.md   # Timestamp format
├── 2025-11-18-learning-plan.md # Can omit time
└── notes.md                     # Simple name ok too
```

## Quick Reference: Agent Loop

```
1. Call LLM with current messages
2. Get response (may include tool calls)
3. If final output → return result
4. If handoff → switch agent, goto 1
5. If tool calls → execute tools, goto 1
```

## Useful SDK Source Files

```
src/agents/
├── agent.py          # Agent class
├── run.py            # Runner & agent loop
├── tools.py          # Tool utilities
├── model_settings.py # Model configuration
├── memory/
│   ├── session.py    # Session protocol
│   └── sqlite_session.py
└── tracing/
    └── ...           # Tracing system
```

## Performance Tips

1. **Use async when possible** - Better for I/O operations
2. **Limit max_turns** - Prevent infinite loops
3. **Use appropriate models** - Smaller models for simple tasks
4. **Cache sessions** - Reuse session objects
5. **Batch tool calls** - Design tools to handle multiple ops

## Common Gotchas

1. **Forgot await** - Remember `await Runner.run()` not just `Runner.run()`
2. **Missing API key** - Set OPENAI_API_KEY environment variable
3. **Session not persisting** - Make sure you reuse the same session object
4. **Tool not called** - Instructions must hint at tool usage
5. **Import errors** - Run from repo root, use `uv run`

## Resources

- **Docs**: https://openai.github.io/openai-agents-python/
- **Examples**: `examples/` directory
- **Tests**: `tests/` directory (great patterns)
- **Learning Plan**: `lab/docs/2025-11-18-learning-plan-15-10.md`
