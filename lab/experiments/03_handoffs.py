"""
Lab Experiment 03: Agent Handoffs

Purpose: Learn how agents can transfer control to other specialized agents
Learning goals:
- Understand handoff mechanism
- Create specialized agents for different tasks
- Learn about triage patterns
"""

import asyncio
from agents import Agent, Runner


# Create specialized agents
spanish_agent = Agent(
    name="SpanishAgent",
    instructions="You only speak Spanish. Respond to all queries in Spanish.",
)

french_agent = Agent(
    name="FrenchAgent",
    instructions="You only speak French. Respond to all queries in French.",
)

english_agent = Agent(
    name="EnglishAgent",
    instructions="You only speak English. Respond to all queries in English.",
)

# Create triage agent that hands off to language-specific agents
triage_agent = Agent(
    name="TriageAgent",
    instructions="""
    You are a language triage agent. Detect the language of the user's message
    and hand off to the appropriate language-specific agent:
    - Spanish messages → SpanishAgent
    - French messages → FrenchAgent
    - English messages → EnglishAgent
    """,
    handoffs=[spanish_agent, french_agent, english_agent],
)


async def main():
    print("=" * 60)
    print("Lab Experiment 03: Agent Handoffs")
    print("=" * 60)

    # Test 1: Spanish handoff
    print("\n[Test 1] Spanish message:")
    result = await Runner.run(triage_agent, "Hola, ¿cómo estás?")
    print(f"Agent used: {result.agent.name if result.agent else 'Unknown'}")
    print(f"Response: {result.final_output}")

    # Test 2: French handoff
    print("\n[Test 2] French message:")
    result = await Runner.run(triage_agent, "Bonjour, comment allez-vous?")
    print(f"Agent used: {result.agent.name if result.agent else 'Unknown'}")
    print(f"Response: {result.final_output}")

    # Test 3: English handoff
    print("\n[Test 3] English message:")
    result = await Runner.run(triage_agent, "Hello, how are you?")
    print(f"Agent used: {result.agent.name if result.agent else 'Unknown'}")
    print(f"Response: {result.final_output}")

    print("\n" + "=" * 60)
    print("Experiment complete!")
    print("Note: The triage agent detected languages and handed off to specialists")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
