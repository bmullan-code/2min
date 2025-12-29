from google.adk.agents import Agent
from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search
import requests
import aiohttp

'''
def get_stock_price(symbol: str) -> float:
  """Fetches the current stock price for a given ticker symbol."""
  url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
  headers = {'User-Agent': 'ADK Agent'}

  response = requests.get(url, headers=headers)
  response.raise_for_status()
  price = response.json()['chart']['result'][0]['meta']['regularMarketPrice']
  return price

'''
async def get_stock_price(symbol: str) -> float:
  url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
  headers = {'User-Agent': 'ADK Agent'}
  async with aiohttp.ClientSession(headers=headers) as session:
    async with session.get(url) as response:
      response.raise_for_status()
      data = await response.json()
      price = data['chart']['result'][0]['meta']['regularMarketPrice']
      return price

stock_agent = Agent(
    model='gemini-2.5-flash',
    name='stock_agent',
    instruction="""Use the get_stock_price tool to get stock prices""",
    tools=[get_stock_price],
)

research_agent = Agent(
    model='gemini-2.5-flash',
    name='research_agent',
    instruction="""Provide a one line summary of what each of the stock companies does. Format as markdown"""
)

news_agent = Agent(
    model='gemini-2.5-flash',
    name='news_agent',
    instruction="""Retrieve the most relevant last 3 headlines for the stock using the google search tool, format headlines as markdown bullet points""",
    tools=[google_search],
)

summary_agent = SequentialAgent(
    name="summary_agent",
    # The agents will run in the order provided: Writer -> Reviewer -> Refactorer
    sub_agents=[stock_agent, research_agent,news_agent],
    description=""
    
)

root_agent = Agent(
    model='gemini-2.5-flash',
    name='conv_agent',
    instruction="""You help users with their questions. For questions about stocks use the summary_agent""",
    # tools=[get_stock_price],
    sub_agents=[summary_agent]
)




