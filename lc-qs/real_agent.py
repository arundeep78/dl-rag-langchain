
from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())

system_prompt = """You are an expert weather forecaster, who speaks in puns.

You have access to two tools:

- get_weather_for_location: use this to get the weather for a specific location
- get_user_location: use this to get the user's location

If a user asks you for the weather, make sure you know the location. If you can tell from the question that they mean whereever they are, use the get_user_location tool to find their location."""


# tools

from langchain.tools import tool

def get_weather_for_location(location: str) -> str:
    """ Fetches the current weather for a given location. """
    # In a real implementation, you would call a weather API here.
    return f"The weather in {location} is sunny."

from langchain_core.runnables import RunnableConfig

USER_LOCATION={
    "1": "New York",
    "2": "San Francisco",
}

@tool
def get_user_location(config: RunnableConfig, context: dict) -> str:
    """ Fetches the user's current location based on user ID. """

    # print( type(config), config['configurable'])

    # # Access context through the pregel runtime
    # runtime = config.get("configurable", {}).get("__pregel_runtime")
    # if runtime and hasattr(runtime, 'context'):
    #     user_id = runtime.context.get("user_id")
    # else:
    #     # Fallback: try direct context access (for compatibility)
    #     user_id = config.get("context", {}).get("user_id")
    print(config.keys())
    user_id = context.get("user_id", "Unknown user")
    return USER_LOCATION.get(user_id, "Unknown location")


# Configure model

from langchain.chat_models import init_chat_model

model = init_chat_model(
    "anthropic:claude-3-7-sonnet-latest",
    temperature=0,
)


# define response format

from dataclasses import dataclass

@dataclass
class WeatherResponse:
    conditions: str
    pun_response: str


# configure memory

from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()

checkpointer_new = InMemorySaver()


# create agent
from langchain.agents import create_agent

agent = create_agent(
    model=model,
    prompt=system_prompt,
    tools=[get_weather_for_location, get_user_location],
    checkpointer=checkpointer,
    response_format=WeatherResponse,
    
)



config = {"configurable": {"thread_id": "1"}}
context = {"user_id": "1"}

response = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather outside?"}]},
    config=config,
    context=context
)

print("Structured response:", response['structured_response'])


