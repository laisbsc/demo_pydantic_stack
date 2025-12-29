import logfire

from pydantic import BaseModel
from pydantic_ai import Agent

logfire.configure()
logfire.instrument_pydantic_ai()

class City(BaseModel):
    name: str
    country: str
    population: int
    tourist_population: int
    landmarks: list[str]


agent = Agent(
    'gateway/openai:gpt-5',
    output_type=City,
    instructions='Extract information about the city',
)
result = agent.run_sync(
    'London is home to over nine million people, making it the largest city in the United Kingdom. Around thirty million tourists visit each year, drawn by landmarks like Big Ben, the Tower of London, and Buckingham Palace.'
)

logfire.span(f'Here is the output in a logfire span: {result.output}')
print(f'Here is the output: {result.output=}')
