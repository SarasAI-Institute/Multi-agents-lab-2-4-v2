"""
Shared LLM configuration for both framework implementations.

Carried forward from Module 1 and extended with a CrewAI config helper. You do not need to modify this file.

Both implementations route through the same OpenRouter API so
token counts appear in a single dashboard for comparison.
"""

import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

# OpenRouter's OpenAI-compatible API. OPENROUTER_BASE_URL is an optional override
# (for example, a local mock server when running the tests offline).
OPENROUTER_BASE_URL = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")


def get_llm_client() -> OpenAI:
    """
    Return an OpenAI client pre-configured to route through OpenRouter.
    Used by the LangGraph implementation (already written in Lab 2.1).
    """
    openrouter_api_key = os.environ.get("OPENROUTER_API_KEY")
    if not openrouter_api_key:
        raise EnvironmentError(
            "OPENROUTER_API_KEY is not set. "
            "In Codespaces it is injected automatically. "
            "Locally, add it to a .env file."
        )
    return OpenAI(
        api_key=openrouter_api_key,
        base_url=OPENROUTER_BASE_URL,
        default_headers={    )


def get_crewai_llm_config() -> dict:
    """
    Return the LLM configuration dict for CrewAI agents.

    CrewAI accepts an `llm` parameter on Agent() that can be a dict or
    a crewai.LLM instance (not a LangChain chat model). The dict is passed
    to crewai.LLM, so model + base_url + the OpenRouter base URL route
    the calls through OpenRouter, the same way as the LangGraph client.

    Usage
    -----
    from crewai import Agent
    agent = Agent(role="PM", llm=get_crewai_llm_config(), ...)
    """
    openrouter_api_key = os.environ.get("OPENROUTER_API_KEY")
    if not openrouter_api_key:
        raise EnvironmentError("OPENROUTER_API_KEY is not set.")
    return {
        "model":    "openrouter/openai/gpt-6-luna",
        "api_key":  openrouter_api_key,
        "base_url": OPENROUTER_BASE_URL,
        "default_headers": {    }


MODEL = "openai/gpt-6-luna"
