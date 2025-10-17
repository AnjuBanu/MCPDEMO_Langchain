from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def test_error_handling():
    print("🔍 Testing error handling and edge cases...")
    
    # Test 1: Invalid server configuration
    print("\n1️⃣ Testing invalid server configuration...")
    try:
        client = MultiServerMCPClient({
            "invalid": {
                "command": "nonexistent_command",
                "args": ["fake.py"],
                "transport": "stdio",
            }
        })
        tools = await client.get_tools()
        print(f"❌ Should have failed but got {len(tools)} tools")
    except Exception as e:
        print(f"✅ Correctly caught error: {type(e).__name__}")
    
    # Test 2: Math server with invalid arguments
    print("\n2️⃣ Testing math server with invalid arguments...")
    try:
        client = MultiServerMCPClient({
            "math": {
                "command": "python3",
                "args": ["mathserver.py", "--invalid-arg"],
                "transport": "stdio",
            }
        })
        tools = await client.get_tools()
        print(f"❌ Should have failed but got {len(tools)} tools")
    except Exception as e:
        print(f"✅ Correctly caught error: {type(e).__name__}")
    
    # Test 3: Weather server not running
    print("\n3️⃣ Testing weather server connection when not running...")
    try:
        client = MultiServerMCPClient({
            "weather": {
                "url": "http://127.0.0.1:9999/mcp",  # Wrong port
                "transport": "streamable_http",
            }
        })
        tools = await client.get_tools()
        print(f"❌ Should have failed but got {len(tools)} tools")
    except Exception as e:
        print(f"✅ Correctly caught connection error: {type(e).__name__}")
    
    # Test 4: Valid math server with invalid tool calls
    print("\n4️⃣ Testing valid math server with invalid tool calls...")
    try:
        client = MultiServerMCPClient({
            "math": {
                "command": "python3",
                "args": ["mathserver.py"],
                "transport": "stdio",
            }
        })
        tools = await client.get_tools()
        print(f"✅ Got {len(tools)} tools from math server")
        
        # Try to call a tool with invalid parameters
        add_tool = next(tool for tool in tools if tool.name == "add")
        try:
            result = await add_tool.ainvoke({"a": "invalid", "b": 3})
            print(f"❌ Should have failed but got: {result}")
        except Exception as e:
            print(f"✅ Correctly caught invalid parameter error: {type(e).__name__}")
            
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    
    print("\n✅ Error handling tests completed!")

if __name__ == "__main__":
    asyncio.run(test_error_handling())
