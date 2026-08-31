import logging
import os
from datetime import datetime
from pprint import pformat

from ollama import chat, ChatResponse
from tools import add, subtract, multiply, divide


def setup_logger():
    os.makedirs("logs", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_file = f"logs/session_{timestamp}.log"

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s\n%(message)s\n",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    return logging.getLogger(__name__), log_file


def log_messages(messages):
    logging.info(
        "MESSAGES:\n%s",
        pformat(messages, sort_dicts=False)
    )


def ask_llm(
    model: str,
    messages: list[dict],
    tools: list | None = None
) -> ChatResponse:

    response: ChatResponse = chat(
        model=model,
        messages=messages,
        tools=tools,
    )

    return response


def execute_tools(
    messages: list[dict],
    response: ChatResponse,
    tools: dict
) -> None:

    messages.append(response.message)

    for tool_call in response.message.tool_calls:

        function_name = tool_call.function.name
        function_args = tool_call.function.arguments

        try:
            tool_result = tools[function_name](**function_args)
        except Exception as e:
            tool_result = f"Tool error: {e}"

        messages.append({
            "role": "tool",
            "tool_name": function_name,
            "content": str(tool_result)
        })


def main():

    logger, log_file = setup_logger()

    model = "qwen3:8b"

    tools = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide
    }

    messages = [
		{
			"role": "system",
			"content": """
				You are a mathematical assistant.

				You have access to mathematical tools for:
				- addition
				- subtraction
				- multiplication
				- division

				Rules:
				1. For every arithmetic operation, you MUST use a mathematical tool.
				2. Never perform arithmetic yourself.
				3. Never estimate or mentally calculate an arithmetic result.
				4. For complex expressions, break the expression into sequential tool calls.
				5. Wait for the result of a tool call before using that result in another tool call.
				6. Tool arguments must always be actual numeric values, never another tool call.
				7. Treat tool results as authoritative.
				8. Do not recalculate or verify a tool result yourself.
				9. Continue calling tools until the entire expression has been evaluated.
				10. Only provide the final answer after all required tool calls are complete.
			"""
		}
	]

    log_messages(messages)

    while True:

        inp = input("User: ")

        if inp == "/quit":
            break

        messages.append({
            "role": "user",
            "content": inp
        })

        log_messages(messages)

        while True:

            response = ask_llm(
                model,
                messages,
                list(tools.values())
            )

            if response.message.tool_calls:

                execute_tools(
                    messages,
                    response,
                    tools
                )

                log_messages(messages)

            else:

                messages.append(response.message)

                log_messages(messages)

                print(f"LLM: {response.message.content}\n")
                break


if __name__ == "__main__":
    main()