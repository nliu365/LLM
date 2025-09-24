"""
Enterprise Configuration Manager - Centralized configuration and LLM client management
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Initialize configuration from environment
load_dotenv()

# AI Model API configuration
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")

# Model behavior parameters
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "deepseek-chat")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2000"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

def get_llm() -> ChatOpenAI:
    """
    Initialize and configure AI client with enterprise settings

    Returns:
        Configured AI client instance
    """
    print("================================================")
    print("Initializing AI client with: API Key: {DEEPSEEK_API_KEY}, Base URL: {DEEPSEEK_BASE_URL}, Model: {DEFAULT_MODEL}, Max Tokens: {MAX_TOKENS}, Temperature: {TEMPERATURE}")
    print("================================================")
    # print(f"Initializing AI client with: API Key: {DEEPSEEK_API_KEY}, Base URL: {DEEPSEEK_BASE_URL}, Model: {DEFAULT_MODEL}, Max Tokens: {MAX_TOKENS}, Temperature: {TEMPERATURE}")
    return ChatOpenAI(
        api_key=DEEPSEEK_API_KEY,
        base_url=DEEPSEEK_BASE_URL,
        model=DEFAULT_MODEL,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE
    )
