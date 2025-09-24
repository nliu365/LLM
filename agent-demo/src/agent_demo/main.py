from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from env_utils import DEEPSEEK_API_KEY
from tools.document_retriever import document_search_tool

if __name__ == "__main__":

    # Initialize enterprise AI client
    ai_client = ChatOpenAI(
        temperature=0.8,
        model='deepseek-chat',
        api_key=DEEPSEEK_API_KEY,
        base_url="https://api.deepseek.com")

    # Configure enterprise assistant prompt
    enterprise_prompt = ChatPromptTemplate.from_messages([
        ('system',
         'You are an enterprise knowledge assistant. Provide accurate, comprehensive answers based on company documentation. If information is not available in the provided documents, clearly state "Based on current company policies, I could not locate relevant information for this inquiry."'),
        ('human', '{input}'),
        MessagesPlaceholder(variable_name='agent_scratchpad', optional=True),
    ])

    # Create intelligent agent with document search capabilities
    intelligent_agent = create_tool_calling_agent(ai_client, [document_search_tool], enterprise_prompt)
    agent_executor = AgentExecutor(agent=intelligent_agent, tools=[document_search_tool])

    # Enterprise knowledge base test scenarios
    TEST_SCENARIOS = [
        "I'm traveling to Shanghai for business meetings, what's the accommodation reimbursement limit, and how much can I claim for 2 days of accommodation?",
        "How many days of annual leave does our company provide?",
        "What's the submission deadline for expense reimbursements?",
        "How long is the probationary period for new employees?",
        "How many days of paid sick leave are available annually?"
    ]

    for i, scenario in enumerate(TEST_SCENARIOS, 1):
        print("*" * 80)
        print(f"{i}. Enterprise Inquiry: {scenario}")

        enterprise_response = agent_executor.invoke({'input': scenario})
        print(f"Enterprise Assistant Response: {enterprise_response['output']}")