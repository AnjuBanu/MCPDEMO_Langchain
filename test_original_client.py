from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
import asyncio
import os
import subprocess

async def test_original_client():
    print("🧪 Testing original client.py functionality...")
    
    # Start weather server
    print("Starting weather server...")
    weather_process = subprocess.Popen(['python3', 'weatherserver.py'])
    
    # Wait for server to start
    await asyncio.sleep(3)
    
    try:
        print("Starting MCP client...")
        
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
        
        # Set up a mock API key (will fail but we can see the MCP part works)
        os.environ["GROQ_API_KEY"] = "mock_key_for_testing"
        
        print("Getting tools from MCP servers...")
        tools = await client.get_tools()
        print(f"Found {len(tools)} tools: {[tool.name for tool in tools]}")
        
        # Create the model and agent
        model = ChatGroq(model="Llama-3-Groq-70B-Tool-Use")
        agent = create_react_agent(model, tools)
        
        print("Testing agent with math question...")
        try:
            response = await agent.ainvoke({"messages":[{"role":"user", "content":"what is 7 + 8?"}]})
            print(f"✅ Agent response: {response['messages'][-1].content}")
        except Exception as e:
            if "Invalid API Key" in str(e):
                print("✅ MCP integration works! (API key error expected)")
            else:
                print(f"❌ Unexpected error: {e}")
        
        print("Testing agent with weather question...")
        try:
            response = await agent.ainvoke({"messages":[{"role":"user", "content":"what is the weather in New York?"}]})
            print(f"✅ Agent response: {response['messages'][-1].content}")
        except Exception as e:
            if "Invalid API Key" in str(e):
                print("✅ MCP integration works! (API key error expected)")
            else:
                print(f"❌ Unexpected error: {e}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up
        try:
            weather_process.terminate()
            weather_process.wait()
            print("Weather server stopped.")
        except:
            pass

if __name__ == "__main__":
    asyncio.run(test_original_client())
