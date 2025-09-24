# LLM

## Prerequisites

Before running any of the services, you need to create a `.env` file in each project directory with the following configuration:

```bash
# Create .env file in each project directory
# Example for agent-demo/.env, mcp-demo/.env, langgraph-demo/.env, rag-demo/.env

DEEPSEEK_API_KEY=your_deepseek_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
DEFAULT_MODEL=deepseek-chat
MAX_TOKENS=2000
TEMPERATURE=0.7
```

**Important**: Replace `your_deepseek_api_key_here` with your actual DeepSeek API key. The `.env` files are excluded from version control for security reasons.

## Projects

### rag-demo
A demonstration program showcasing enterprise-level RAG (Retrieval-Augmented Generation) effects. By comparing the differences in responses from large language models with and without RAG, it intuitively demonstrates how RAG technology leverages enterprise-specific knowledge bases to provide accurate and reliable answers.

### agent-demo
Demonstrates intelligent agents (Agents) that can perceive, make decisions, and execute actions to achieve goals. The core architecture adopts the ReAct (Reasoning + Acting) pattern.

### mcp-demo
Self-developed intelligent agent that integrates with the Dify platform through LangChain MCP Server.

### langgraph-demo
Demonstrates enterprise-level intelligent process orchestration through LangGraph.



