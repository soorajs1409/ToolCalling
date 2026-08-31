from agent.agent import Agent
from tools import TOOLS


SYSTEM_PROMPT = """
	You are an AI assistant with access to tools.

	Available tools include:
	- addition
	- subtraction
	- multiplication
	- division
	- current date
	- current time

	Rules:

	1. For every arithmetic operation, use the mathematical tools.
	2. Never perform arithmetic yourself.
	3. For complex expressions, break them into sequential tool calls.
	4. Wait for the result of a tool before using it in another operation.
	5. Tool arguments must contain actual values.
	6. Treat tool results as authoritative.
	7. Do not recalculate tool results yourself.
"""


def main():

    agent = Agent(
        model="qwen3:8b",
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT
    )

    while True:

        user_input = input("User: ")

        if user_input == "/quit":
            break

        response = agent.run(user_input)

        print(f"LLM: {response}\n")


if __name__ == "__main__":
    main()