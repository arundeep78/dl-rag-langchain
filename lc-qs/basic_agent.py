from langchain.agents import create_agent

from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())


def get_weather(city: str) -> str:
    """ Fetches the current weather for a given city. """
    # In a real implementation, you would call a weather API here.
    return f"The weather in {city} is sunny."

get_weather("New York")

agent = create_agent(
    tools=[get_weather],
    model="anthropic:claude-3-7-sonnet-latest",
    prompt="You are a helpful assistant that provides weather information.",

)


# run the agent with a sample input
response = agent.invoke(
    {   "messages":[
            {"role":"user", "content": "What's the weather in New York?"}
            ]
    }
    )

response["messages"][3]