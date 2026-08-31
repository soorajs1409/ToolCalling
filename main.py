from ollama import chat, ChatResponse
from tools import add, subtract, multiply, divide

def ask_llm(model: str, messages: list[dict], tools: list | None = None) -> ChatResponse:
	response: ChatResponse = chat(
		model = model,
		messages=messages,
		tools=tools,
	)

	return response

def execute_tools(messages: list[dict], response: ChatResponse, tools: list | None = None) -> None:
	messages.append(response.message)

	for tool_call in response.message.tool_calls:
		function_name = tool_call.function.name

	function_args = tool_call.function.arguments

	print("-------------")
	print(function_name)
	print(function_args)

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
			"content": "Answer should be returned only as plain text"
		}
]

	while True:

		inp = input("User: ")

		if inp == "/quit":
			break

		messages.append({
			"role": "user",
			"content": inp
		})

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
			else:
				print(f"LLM: {response.message.content}\n")
				break

if __name__ == "__main__":
	main() 