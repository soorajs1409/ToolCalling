from ollama import ChatResponse
from pydantic import ValidationError

from schemas.arithmetic import TwoNumbers

def execute_tools(
	messages: list[dict],
	response: ChatResponse,
	tools: dict
) -> None:

	messages.append(response.message)

	for tool_call in response.message.tool_calls:

		function_name = tool_call.function.name
		function_args = tool_call.function.arguments

		print("-------------")
		print("Tool:", function_name)
		print("Arguments:", function_args)

		if function_name not in tools:

			tool_result = (
				f"Tool error: unknown tool "
				f"'{function_name}'"
			)

		elif any(
			isinstance(value, dict)
			for value in function_args.values()
		):

			tool_result = (
				"Tool error: arguments must contain "
				"actual values, not another tool call."
			)

		else:

			try:

				if function_name in {
					"add",
					"subtract",
					"multiply",
					"divide"
				}:

					numbers = TwoNumbers(**function_args)

					tool_result = tools[function_name](
						numbers.a,
						numbers.b
					)

				else:

					tool_result = tools[function_name](
						**function_args
					)

			except ValidationError as e:

				tool_result = (
					f"Invalid arguments: {e}"
				)

			except Exception as e:

				tool_result = (
					f"Tool error: {e}"
				)

		print("Result:", tool_result)

		messages.append({
			"role": "tool",
			"tool_name": function_name,
			"content": str(tool_result)
		})