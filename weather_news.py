
import asyncio
import os

from dotenv import load_dotenv
from ddgs import DDGS

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient


# Load environment variables from .env
load_dotenv()


# --------------------------------------------------
# TOOL: SEARCH WEATHER NEWS
# --------------------------------------------------

def search_weather_news(city: str) -> str:
    """
    Search the internet for recent weather news and
    weather-related updates for the specified city.

    Args:
        city: Name of the city to search for.

    Returns:
        Weather-related news search results.
    """

    try:
        results = DDGS().news(
            query=f"{city} weather news today",
            max_results=5
        )

        if not results:
            return f"No weather news found for {city}."

        formatted_results = []

        for item in results:
            title = item.get("title", "No title")
            body = item.get("body", "No description")
            source = item.get("source", "Unknown source")
            date = item.get("date", "Date unavailable")
            url = item.get("url", "")

            formatted_results.append(
                f"Title: {title}\n"
                f"Description: {body}\n"
                f"Source: {source}\n"
                f"Date: {date}\n"
                f"URL: {url}\n"
            )

        return "\n".join(formatted_results)

    except Exception as e:
        return f"Weather news search failed: {str(e)}"


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

async def main():

    # Check API key
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("ERROR: OPENAI_API_KEY is missing.")
        print("Add your API key inside the .env file.")
        return

    # Create OpenAI model client
    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key
    )

    # Create AutoGen assistant agent
    agent = AssistantAgent(
        name="weather_news",

        model_client=model_client,

        tools=[search_weather_news],

        system_message="""
        You are a Weather News Assistant.

        Your responsibilities:
        1. Search for recent weather news for the city
           provided by the user.
        2. Always use the search_weather_news tool
           to obtain information.
        3. Summarize the search results clearly.
        4. Do not invent weather information.
        5. If the search results are unavailable,
           clearly mention that.
        6. Your final answer must contain exactly
           THREE short lines.
        7. Keep the response simple and useful.
        8. Do not add introductions, conclusions,
           or extra paragraphs.
        """,

        reflect_on_tool_use=True
    )

    try:

        # Ask user for city
        city = input("Which city? ").strip()

        if not city:
            print("Please enter a city name.")
            return

        # Run the agent
        task = (
            f"Find the latest weather news for {city}. "
            "Use the search tool and respond in exactly "
            "3 short lines."
        )

        await Console(
            agent.run_stream(task=task)
        )

    finally:

        # Close model client
        await model_client.close()


# --------------------------------------------------
# ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    asyncio.run(main())
