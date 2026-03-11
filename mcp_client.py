"""
MCP Client for Model Context Protocol Communication
"""

import sys
import json
import asyncio
from typing import Optional, Any, Dict, List
from contextlib import AsyncExitStack

from pydantic import AnyUrl
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client


class MCPClient:
    def __init__(self, command: str, args: List[str], env: Optional[Dict[str, str]] = None):
        self._command = command
        self._args = args
        self._env = env
        self._session: Optional[ClientSession] = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()

    async def connect(self) -> None:
        server_params = StdioServerParameters(
            command=self._command,
            args=self._args,
            env=self._env,
        )
        
        stdio_transport = await self._exit_stack.enter_async_context(
            stdio_client(server_params)
        )
        
        stdio_reader, stdio_writer = stdio_transport
        self._session = await self._exit_stack.enter_async_context(
            ClientSession(stdio_reader, stdio_writer)
        )
        
        await self._session.initialize()

    def session(self) -> ClientSession:
        if self._session is None:
            raise ConnectionError("Client session not initialized. Call connect() first.")
        return self._session

    # Tool operations
    async def list_tools(self) -> List[types.Tool]:
        result = await self.session().list_tools()
        return result.tools

    async def call_tool(self, tool_name: str, tool_input: Dict[str, Any]) -> Optional[types.CallToolResult]:
        return await self.session().call_tool(tool_name, tool_input)

    # Prompt operations
    async def list_prompts(self) -> List[types.Prompt]:
        result = await self.session().list_prompts()
        return result.prompts

    async def get_prompt(self, prompt_name: str, args: Dict[str, str]) -> List[Any]:
        result = await self.session().get_prompt(prompt_name, args)
        return result.messages

    # Resource operations
    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        
        # Verifica se há conteúdo antes de acessar o índice
        if not result.contents:
            return None
            
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)
            return resource.text

        return resource

    # Session management
    async def cleanup(self) -> None:
        try:
            await self._exit_stack.aclose()
        finally:
            self._session = None

    async def __aenter__(self):
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.cleanup()


# Example usage
async def main() -> None:
    async with MCPClient(
        command="uv",
        args=["run", "mcp_server.py"],
    ) as client:
        tools = await client.list_tools()
        print(f"Available tools: {[tool.name for tool in tools]}")
        
        prompts = await client.list_prompts()
        print(f"Available prompts: {[prompt.name for prompt in prompts]}")


if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    
    asyncio.run(main())
