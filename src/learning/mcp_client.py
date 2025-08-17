from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

import os
from dotenv import load_dotenv

load_dotenv(override=True)


async def run_mcp_client_example():


    os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

    # Initialize the LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    # Initialize the MCP client
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["src/tools/math_server.py"],
                "transport": "stdio"
            },
            "weather":{
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http"
            },
        }
    )

    # Get the tools
    tools = await client.get_tools()

    # Create the agent
    agent = create_react_agent(
        model=llm,
        tools=tools,
    )

    math_response = await agent.ainvoke({
        "messages": [
            {
                "role": "user",
                "content": "What is 10 + 14? Then multiply the result by 322. Then add 10 to the result."
            }
        ]
    })

    print("Math Response: ", math_response["messages"][-1].content)

    weather_response = await agent.ainvoke({
        "messages": [
            {
                "role": "user",
                "content": "What is the weather in Mumbai?"
            }
        ]
    })

    print("Weather Response: ", weather_response["messages"][-1].content)
    