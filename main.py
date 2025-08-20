from agents import Agent,Runner,RunConfig,AsyncOpenAI,OpenAIChatCompletionsModel,function_tool
from dotenv import load_dotenv,find_dotenv
import os
from tools.weather_tool import get_weather
from tools.addition_tool import addition

load_dotenv(find_dotenv(),override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_base_url = os.getenv("BASE_URL")
gemini_ai_model = os.getenv("AI_MODEL")


external_client = AsyncOpenAI(api_key=gemini_api_key,base_url=gemini_base_url)

Model = OpenAIChatCompletionsModel(openai_client=external_client,model=gemini_ai_model)



simple_agent = Agent(
    name=" Simple Agent",
    instructions="You are a simple agent choose best agent as per the user prompt  ",
    tools=[get_weather,addition]
)
config = RunConfig(model=Model,model_provider=external_client,tracing_disabled=True)
prompt = input("Enter Your Question ")
result = Runner.run_sync(simple_agent,prompt,run_config=config)

print(result.final_output)