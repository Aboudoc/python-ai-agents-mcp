import asyncio
import os
from anthropic import AsyncAnthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.session import RequestContext
from mcp.types import (
    CreateMessageRequestParams,
    CreateMessageResult,
    TextContent,
)

anthropic_client = AsyncAnthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

model = "claude-sonnet-4-0"   # or claude-sonnet-4, claude-opus-4-0 etc.

server_params = StdioServerParameters(
    command="uv",
    args=["run", "server.py"],   # your MCP server
)


async def call_claude(messages: list, max_tokens: int = 4000):
    """Proper function to call Claude"""
    response = await anthropic_client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": m.role, "content": m.content.text} for m in messages 
                 if hasattr(m.content, "text")],
        temperature=0.7,
    )
    
    text = "".join(
        block.text for block in response.content if hasattr(block, "text")
    )
    return text


async def sampling_callback(
    context: RequestContext, 
    params: CreateMessageRequestParams
) -> CreateMessageResult:
    """Callback called by the server when it wants Claude to generate text"""
    print(f"🔄 Sampling requested - {len(params.messages)} messages")

    text = await call_claude(params.messages, params.max_tokens or 4000)

    return CreateMessageResult(
        role="assistant",
        model=model,
        content=TextContent(type="text", text=text),
    )


async def run():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(
            read, 
            write, 
            sampling_callback=sampling_callback
        ) as session:
            
            await session.initialize()
            print("✅ Connected to the MCP server")

            # Example of tool call
            result = await session.call_tool(
                name="summarize",
                arguments={"text_to_summarize": "Lots of text to summarize here..."}
            )
            
            print("Tool result:")
            for content in result.content:
                print(content.text if hasattr(content, "text") else content)


if __name__ == "__main__":
    asyncio.run(run())