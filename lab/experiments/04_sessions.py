"""
Lab Experiment 04: Session Memory

Purpose: Learn how to maintain conversation history across multiple runs
Learning goals:
- Understand session-based memory
- Use SQLiteSession for persistent conversations
- See how agents remember context
"""

import asyncio
from agents import Agent, Runner, SQLiteSession


# Create an agent
agent = Agent(
    name="MemoryAgent",
    instructions="You are a helpful assistant. Reply concisely but remember previous context.",
)


async def main():
    print("=" * 60)
    print("Lab Experiment 04: Session Memory")
    print("=" * 60)

    # Create a session (stored in lab/experiments/lab_sessions.db)
    session = SQLiteSession("user_001", "lab_sessions.db")

    # Test 1: First interaction
    print("\n[Test 1] First message - establishing context:")
    result = await Runner.run(
        agent,
        "My name is Alex and I'm learning about AI agents.",
        session=session
    )
    print(f"Response: {result.final_output}")

    # Test 2: Reference previous context
    print("\n[Test 2] Second message - testing memory:")
    result = await Runner.run(
        agent,
        "What's my name?",
        session=session
    )
    print(f"Response: {result.final_output}")

    # Test 3: More context
    print("\n[Test 3] Adding more context:")
    result = await Runner.run(
        agent,
        "I'm particularly interested in handoffs between agents.",
        session=session
    )
    print(f"Response: {result.final_output}")

    # Test 4: Testing full context retention
    print("\n[Test 4] Testing full memory:")
    result = await Runner.run(
        agent,
        "Can you summarize what you know about me?",
        session=session
    )
    print(f"Response: {result.final_output}")

    # Test 5: Different session (new conversation)
    print("\n[Test 5] New session - should not remember Alex:")
    new_session = SQLiteSession("user_002", "lab_sessions.db")
    result = await Runner.run(
        agent,
        "What's my name?",
        session=new_session
    )
    print(f"Response: {result.final_output}")

    print("\n" + "=" * 60)
    print("Experiment complete!")
    print("Note: Session 1 remembered context, Session 2 didn't")
    print("Database stored at: lab/experiments/lab_sessions.db")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
