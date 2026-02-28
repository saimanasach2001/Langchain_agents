from langchain.agents import initialize_agent,AgentType
from langchain.tools import tool
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
import requests

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1-0528",
    task="text-generation",
    huggingfacehub_api_token="",
    max_tokens=512
)


model= ChatHuggingFace(llm=llm)


@tool("get_weather", description="Call local weather API and return JSON summary.")
def get_weather(city: str) -> str:
    """
    Call the local FastAPI weather endpoint and return a short, human-readable summary.
    Input: city name (str).
    Output: a JSON string with temperature (°C) or an error message.
    """

    url='http://127.0.0.1:8000/weather'
    params={'city':city}
    try :
        response= requests.get(url, params=params)
        return response.text
    except:
        response='API Call Failed! Unable to retrieve the weather for the city'
        return response

agent = initialize_agent(
    tools=[get_weather],
    llm=model,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    handle_parsing_errors=True
)
response = agent.invoke("What is the weather in Chennai?")
print(response)