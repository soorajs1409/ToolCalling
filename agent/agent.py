from agent.llm import ask_llm
from agent.tool_executor import execute_tools

from utils import log_messages, setup_logger

class Agent:
	def __init__(self, model: str, tools_meta: dict, system_prompt: str):
		self.model = model
		self.tools_meta = tools_meta
		self.tools = [tool["function"] for tool in tools_meta.values()]
	

		self.messages = [
			{
				"role": "system",
				"content": system_prompt
			}
		]

		setup_logger()

	def run(self, user_input: str) -> str:

		self.messages.append({
			"role": "user",
			"content": user_input
		})

		while True:
			response = ask_llm(
				self.model,
				self.messages,
				self.tools
			)

			if not response.message.tool_calls:
				self.messages.append(
					response.message
				)

				log_messages(self.messages)
				return response.message.content
			
			execute_tools(
				self.messages,
				response,
				self.tools_meta
			)
