import asyncio
import os
from contextlib import AsyncExitStack
from typing import Optional

from anthropic import AsyncAnthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import (
    CreateMessageRequestParams,
    CreateMessageResult,
    TextContent,
    SamplingMessage,
)

# Example combining AsyncAnthropic + MCP Client with a sampling callback.



async def handle_sampling(
    request: CreateMessageRequestParams,
) -> CreateMessageResult:
    """
    Callback called by the MCP server when it wants the client
    to do a "sampling" (text generation with Claude).
    """
    print(f"🔄 Sampling requested by the server: {len(request.messages)} messages")

    # We use AsyncAnthropic to respond to the server's request
    async with AsyncAnthropic(api_key=os.getenv("ANTHROPIC_API_KEY")) as anthropic:
        response = await anthropic.messages.create(
            model=request.model or "claude-sonnet-4",  # or claude-opus-4, etc.
            max_tokens=request.max_tokens or 1024,
            temperature=request.temperature or 0.7,
            messages=[msg.model_dump() for msg in request.messages],  # conversion
            system=request.system or None,
        )

        # We return the result in the expected format by MCP
        return CreateMessageResult(
            content=TextContent(type="text", text=response.content[0].text),
            model=response.model,
            stop_reason=response.stop_reason,
        )


class MCPClient:
    def __init__(self):
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
        self.anthropic = AsyncAnthropic()  # main client

    async def connect_to_server(self, server_command: list[str]):
        """Connect to the MCP server via stdio (e.g. a local Python server)"""
        server_params = StdioServerParameters(
            command=server_command[0],
            args=server_command[1:],
            env=None,
        )

        stdio_transport = await self.exit_stack.enter_async_context(
            stdio_client(server_params)
        )
        self.stdio, self.write = stdio_transport

        # We pass the sampling callback here
        self.session = await self.exit_stack.enter_async_context(
            ClientSession(
                self.stdio,
                self.write,
                sampling_callback=handle_sampling,   # @audit Important
            )
        )

        await self.session.initialize()
        print("✅ Connected to the MCP server with sampling enabled!")

    async def chat(self, user_message: str):
        if not self.session:
            raise RuntimeError("No MCP session connected")

        response = await self.anthropic.messages.create(
            model="claude-sonnet-4",
            max_tokens=1024,
            messages=[{"role": "user", "content": user_message}],
            # MCP tools will be automatically injected if the server exposes them
        )

        print("Claude :", response.content[0].text)

    async def cleanup(self):
        await self.exit_stack.aclose()


async def main():
    client = MCPClient()

    # Example: launch a simple MCP server (replace with your own server)
    await client.connect_to_server(["python", "-m", "mcp_simple_tool"])  # or your own server

    try:
        await client.chat("Bonjour, peux-tu utiliser les outils disponibles ?")
        # You can make multiple calls, the sampling will work each time
    finally:
        await client.cleanup()


if __name__ == "__main__":
    asyncio.run(main())