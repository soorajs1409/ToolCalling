from ollama import chat, ChatResponse

def ask_llm(
    model: str,
    messages: list[dict],
    tools: list | None = None
) -> ChatResponse:

    return chat(
        model=model,
        messages=messages,
        tools=tools
    )