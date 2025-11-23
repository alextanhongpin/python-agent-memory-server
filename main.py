import openai
from agent_memory_client import (
    MemoryAPIClient,
    MemoryClientConfig,
)

memory_client = MemoryAPIClient(MemoryClientConfig(base_url="http://localhost:8000"))
openai_client = openai.AsyncClient(
    api_key="ollama", base_url="http://localhost:11434/v1"
)


async def chat_with_memory(message: str, session_id: str):
    # Get memory-enriched context.
    context = await memory_client.memory_prompt(
        query=message,
        session_id=session_id,
        model_name="gpt-oss:20b",
        long_term_search={"text": message, "limit": 5},
    )

    messages = [
        {"role": msg["role"], "content": msg["content"]["text"]}
        for msg in context["messages"]
    ] + [{"role": "user", "content": message}]

    # Send to OpenAI with context.
    response = await openai_client.chat.completions.create(
        model="gpt-oss:20b", messages=messages
    )

    # Store the conversation.
    conversation = {
        "messages": [
            {"role": "user", "content": message},
            {"role": "assistant", "content": response.choices[0].message.content},
        ]
    }
    await memory_client.append_messages_to_working_memory(
        session_id=session_id, messages=conversation["messages"]
    )

    return response.choices[0].message.content


async def main():
    # First conversation.
    response1 = await chat_with_memory(
        "Hi! I love Italian food, especially pasta like carbonara.", "my-session-123"
    )
    print(f"AI: {response1}")

    # Later conversation - AI will remember your food preferences.
    response2 = await chat_with_memory(
        "Can you recommend a good recipe for dinner?", "my-session-123"
    )
    print(f"AI: {response2}")


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
