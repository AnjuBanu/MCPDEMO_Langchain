from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import subprocess
import time

async def test_full_client():
    try:
        print("🧪 Testing full client with both math and weather servers...")
        
        # Start weather server in background
        print("Starting weather server...")
        weather_process = subprocess.Popen(['python3', 'weatherserver.py'])
        
        # Wait for server to start
        await asyncio.sleep(3)
        
        # Set up the client with both servers
        client = MultiServerMCPClient(
            {
                "math": {
                    "command": "python3",
                    "args": ["mathserver.py"],
                    "transport": "stdio",
                },
                "weather": {
                    "url": "http://127.0.0.1:8000/mcp",
                    "transport": "streamable_http",
                }
            }
        )
        
        print("Getting tools from both MCP servers...")
        tools = await client.get_tools()
        print(f"Found {len(tools)} tools: {[tool.name for tool in tools]}")
        
        # Test math tools
        print("\n🧮 Testing math tools...")
        add_tool = next(tool for tool in tools if tool.name == "add")
        result = await add_tool.ainvoke({"a": 15, "b": 25})
        print(f"15 + 25 = {result}")
        
        # Test weather tool
        print("\n🌤️ Testing weather tool...")
        weather_tool = next(tool for tool in tools if tool.name == "get_weather")
        result = await weather_tool.ainvoke({"city": "San Francisco"})
        print(f"Weather in San Francisco: {result}")
        
        print("\n✅ Full client test completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during full client test: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up weather server
        try:
            weather_process.terminate()
            weather_process.wait()
            print("Weather server stopped.")
        except:
            pass

if __name__ == "__main__":
    asyncio.run(test_full_client())
