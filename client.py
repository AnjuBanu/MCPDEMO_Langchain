from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
import asyncio
import os

load_dotenv()

async def main():
    try:
        print("Starting MCP client...")
        
        # Set up the client with both servers
        client = MultiServerMCPClient(
            {
                "math": {
                    "command": "python",
                    "args": ["mathserver.py"],
                    "transport": "stdio",
                },
                "weather": {
                    "url": "http://127.0.0.1:8000/mcp",
                    "transport": "streamable_http",
                }
            }
        )
        
        # Set up the API key
        groq_key = os.getenv("GROQ_API_KEY")
        if not groq_key:
            print("ERROR: GROQ_API_KEY not found in environment variables")
            return
        os.environ["GROQ_API_KEY"] = groq_key
        
        print("Getting tools from MCP servers...")
        tools = await client.get_tools()
        print(f"Found {len(tools)} tools: {[tool.name for tool in tools]}")
        
        # Create the model and agent
        model = ChatGroq(model="llama-3.3-70b-versatile")
        agent = create_react_agent(model, tools)
        
        print("Asking agent about weather in CA...")
        response = await agent.ainvoke({"messages":[{"role":"user", "content":"what is the value of 4+4"}]})
        
        # Print the response
        last_message = response['messages'][-1]
        print(f"Agent response: {last_message.content}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

asyncio.run(main())