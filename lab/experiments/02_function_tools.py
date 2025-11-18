"""
Lab Experiment 02: Function Tools

Purpose: Learn how to create and use custom tools with agents
Learning goals:
- Create function tools with @function_tool decorator
- Understand tool calling by agents
- See how agents use tools to accomplish tasks
"""

import asyncio
from agents import Agent, Runner, function_tool


# Define custom tools
@function_tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    # In a real app, this would call a weather API
    weather_data = {
        "Tokyo": "sunny and 22°C",
        "London": "cloudy and 15°C",
        "New York": "rainy and 18°C",
    }
    return weather_data.get(city, f"Weather data not available for {city}")


@function_tool
def calculate_area(width: float, height: float) -> float:
    """Calculate the area of a rectangle."""
    return width * height


@function_tool
def get_fun_fact(topic: str) -> str:
    """Get a fun fact about a topic."""
    facts = {
        "python": "Python was named after Monty Python, not the snake!",
        "ai": "The term 'Artificial Intelligence' was coined in 1956.",
        "agents": "AI agents can use tools just like humans use calculators!",
    }
    return facts.get(topic.lower(), f"No fun fact available for {topic}")


# Create agent with tools
agent = Agent(
    name="ToolAgent",
    instructions="You are a helpful assistant with access to various tools. Use them when needed.",
    tools=[get_weather, calculate_area, get_fun_fact],
)


async def main():
    print("=" * 60)
    print("Lab Experiment 02: Function Tools")
    print("=" * 60)

    # Test 1: Weather tool
    print("\n[Test 1] Using weather tool:")
    result = await Runner.run(agent, "What's the weather in Tokyo?")
    print(f"Response: {result.final_output}")

    # Test 2: Calculate area
    print("\n[Test 2] Using calculate_area tool:")
    result = await Runner.run(agent, "What's the area of a rectangle 5.5 meters wide and 3.2 meters tall?")
    print(f"Response: {result.final_output}")

    # Test 3: Fun fact
    print("\n[Test 3] Using get_fun_fact tool:")
    result = await Runner.run(agent, "Tell me a fun fact about Python")
    print(f"Response: {result.final_output}")

    # Test 4: Multiple tools in one query
    print("\n[Test 4] Agent deciding which tool to use:")
    result = await Runner.run(agent, "Get me weather for London and a fun fact about AI")
    print(f"Response: {result.final_output}")

    print("\n" + "=" * 60)
    print("Experiment complete!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
