"""
Lab Experiment 01: Hello World Agent

Purpose: Learn the basics of creating and running an agent
Learning goals:
- Understand Agent creation
- Learn about Runner.run_sync()
- See how instructions guide agent behavior
"""

from agents import Agent, Runner

# Create a simple agent with instructions
agent = Agent(
    name="HelloAgent",
    instructions="You are a helpful assistant. Be concise and friendly.",
)

# Run the agent with a simple query
def main():
    print("=" * 60)
    print("Lab Experiment 01: Hello World Agent")
    print("=" * 60)

    # Test 1: Simple greeting
    print("\n[Test 1] Simple greeting:")
    result = Runner.run_sync(agent, "Say hello!")
    print(f"Response: {result.final_output}")

    # Test 2: Writing a haiku
    print("\n[Test 2] Creative task:")
    result = Runner.run_sync(agent, "Write a haiku about learning AI.")
    print(f"Response:\n{result.final_output}")

    # Test 3: Simple question
    print("\n[Test 3] Informational query:")
    result = Runner.run_sync(agent, "What is an AI agent in 1 sentence?")
    print(f"Response: {result.final_output}")

    print("\n" + "=" * 60)
    print("Experiment complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
