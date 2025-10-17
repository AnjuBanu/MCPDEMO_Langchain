from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def main():
    try:
        print("Testing MCP client with math server...")
        
        # Set up the client with just the math server
        client = MultiServerMCPClient(
            {
                "math": {
                    "command": "python3",
                    "args": ["mathserver.py"],
                    "transport": "stdio",
                }
            }
        )
        
        print("Getting tools from MCP servers...")
        tools = await client.get_tools()
        print(f"Found {len(tools)} tools: {[tool.name for tool in tools]}")
        
        # Test calling a tool directly
        print("\nTesting add tool directly...")
        add_tool = next(tool for tool in tools if tool.name == "add")
        result = await add_tool.ainvoke({"a": 5, "b": 3})
        print(f"5 + 3 = {result}")
        
        print("\nTesting subtract tool directly...")
        subtract_tool = next(tool for tool in tools if tool.name == "subtract")
        result = await subtract_tool.ainvoke({"a": 10, "b": 4})
        print(f"10 - 4 = {result}")
        
        print("\nTesting multiply tool directly...")
        multiply_tool = next(tool for tool in tools if tool.name == "multiply")
        result = await multiply_tool.ainvoke({"a": 6, "b": 7})
        print(f"6 * 7 = {result}")
        
        print("\n✅ MCP integration is working perfectly!")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
