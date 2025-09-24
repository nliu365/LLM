#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src', 'agent_demo'))
from env_utils import DEEPSEEK_API_KEY
from langchain_openai import ChatOpenAI

print(f"API Key: {DEEPSEEK_API_KEY}")

# Test the API key
try:
    llm = ChatOpenAI(
        temperature=0.8,
        model='deepseek-chat',
        api_key=DEEPSEEK_API_KEY,
        base_url="https://api.deepseek.com"
    )
    
    # Simple test
    response = llm.invoke("Hello, can you say 'API test successful'?")
    print("API Test Result:", response.content)
    
except Exception as e:
    print(f"API Test Failed: {e}")