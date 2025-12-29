#!/usr/bin/env python3
"""
Main entry point to run the stock agent.
"""
import asyncio
from parallel.agent import root_agent


async def main():
    """Run the agent interactively."""
    print("Stock Agent initialized. Type 'quit' or 'exit' to stop.")
    print("Example: 'What's the stock price for GOOGL?'\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break

            if not user_input:
                continue

            # Run the agent with the user's input
            response = await root_agent.run(user_input)
            print(f"\nAgent: {response}\n")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    asyncio.run(main())
