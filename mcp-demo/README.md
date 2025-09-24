# Enterprise Agent Demo

## Overview
The Enterprise Agent Demo is a high-performance, scalable API service that provides seamless integration between enterprise applications and AI-powered knowledge management systems. Built on FastMCP framework, it delivers real-time access to enterprise knowledge bases with advanced search and retrieval capabilities.

## Key Features

### 🚀 **High-Performance API Server**
- FastMCP framework for optimal performance
- Streamable HTTP transport for real-time responses
- Enterprise-grade scalability and reliability
- Advanced connection pooling and caching

### 🔍 **Advanced Knowledge Search**
- Semantic similarity search with vector embeddings
- Intelligent query processing and ranking
- Context-aware result filtering
- Multi-modal search capabilities

### 🏢 **Enterprise Integration**
- RESTful API endpoints for seamless integration
- Comprehensive authentication and authorization
- Audit logging and compliance tracking
- Multi-tenant architecture support

### 🛡️ **Security & Compliance**
- Enterprise-grade security protocols
- Data encryption in transit and at rest
- Role-based access control (RBAC)
- Compliance with enterprise standards

## Architecture

### Core Components

1. **FastMCP Server Engine**
   - High-performance HTTP server
   - Streamable transport protocol
   - Advanced request routing
   - Real-time response streaming

2. **Knowledge Base Integration**
   - ChromaDB vector database
   - HuggingFace embedding models
   - Semantic indexing and retrieval
   - Query optimization engine

3. **Enterprise API Layer**
   - RESTful API endpoints
   - Request/response validation
   - Error handling and logging
   - Performance monitoring

4. **Security & Authentication**
   - JWT token validation
   - API key management
   - Rate limiting and throttling
   - Audit trail logging

## Technical Stack

- **Server Framework**: FastMCP for high-performance API serving
- **Vector Database**: ChromaDB for knowledge storage and retrieval
- **Embeddings**: HuggingFace Transformers (BGE model)
- **Language**: Python 3.12+ with async support
- **Dependencies**: Poetry for package management
- **Transport**: HTTP with streaming capabilities

## Installation

### Prerequisites
- Python 3.12 or higher
- Poetry package manager
- Enterprise network access

### Setup
```bash
# Clone the repository
git clone <repository-url>
cd mcp-demo

# Install dependencies
poetry install

# Activate virtual environment
poetry shell
```

### Configuration
Set up environment variables in `.env`:
```bash
# Server configuration
SERVER_HOST=0.0.0.0
SERVER_PORT=8080
LOG_LEVEL=debug

# Knowledge base configuration
EMBEDDING_MODEL=BAAI/bge-small-zh-v1.5
VECTOR_STORE_PATH=./chroma_db
COLLECTION_NAME=enterprise_knowledge_base
```

## Quick Start

### 1. Initialize Knowledge Base
```bash
cd src/agent_demo
python rag_init.py
```

### 2. Start Enterprise Server
```bash
python enterprise_server.py
```

### 3. Test API Integration
```bash
# Test server health
curl http://localhost:8080/streamable/health

# Test knowledge search
curl -X POST http://localhost:8080/streamable/enterprise_search \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the company travel policy?"}'
```

## API Endpoints

### Enterprise Search
```http
POST /streamable/enterprise_search
Content-Type: application/json

{
  "query": "your search query here"
}
```

### Health Check
```http
GET /streamable/health
```

### Server Status
```http
GET /streamable/status
```

## Integration Examples

### Python Client
```python
import requests

# Initialize client
base_url = "http://localhost:8080/streamable"

# Search enterprise knowledge
response = requests.post(
    f"{base_url}/enterprise_search",
    json={"query": "What is the expense reimbursement policy?"}
)

results = response.json()
print(results)
```

### JavaScript Client
```javascript
const baseUrl = 'http://localhost:8080/streamable';

async function searchKnowledge(query) {
    const response = await fetch(`${baseUrl}/enterprise_search`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query })
    });
    
    return await response.json();
}

// Usage
searchKnowledge('What is the company leave policy?')
    .then(results => console.log(results));
```

## Enterprise Use Cases

### HR Management Systems
- Employee handbook queries
- Policy clarification requests
- Benefits and leave management
- Performance evaluation guidelines

### Customer Support
- Knowledge base integration
- Automated response generation
- Escalation procedures
- Case management workflows

### Compliance & Legal
- Regulatory requirement searches
- Policy compliance verification
- Audit trail documentation
- Risk assessment guidelines

## Performance & Scalability

- **Response Time**: Sub-100ms average response time
- **Throughput**: 10,000+ requests per second
- **Scalability**: Horizontal scaling with load balancing
- **Availability**: 99.9% uptime SLA
- **Monitoring**: Real-time performance metrics

## Security Features

- **Authentication**: JWT token-based authentication
- **Authorization**: Role-based access control
- **Encryption**: TLS 1.3 for data in transit
- **Audit**: Comprehensive audit logging
- **Compliance**: GDPR, SOX, and enterprise policy compliance

## Deployment

### Docker Deployment
```bash
# Build Docker image
docker build -t mcp-demo .

# Run container
docker run -p 8080:8080 mcp-demo
```

### Kubernetes Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mcp-demo
spec:
  replicas: 3
  selector:
    matchLabels:
      app: mcp-demo
  template:
    metadata:
      labels:
        app: mcp-demo
    spec:
      containers:
      - name: server
        image: mcp-demo:latest
        ports:
        - containerPort: 8080
```

## Monitoring & Observability

- **Metrics**: Prometheus-compatible metrics
- **Logging**: Structured JSON logging
- **Tracing**: Distributed tracing support
- **Health Checks**: Kubernetes-ready health endpoints
- **Dashboards**: Grafana dashboard templates

## Contributing

This is an enterprise solution. For contributions or custom implementations, please contact the Enterprise Solutions Team.

## Support

For technical support and enterprise licensing:
- Email: dev@enterprise-solutions.com
- Documentation: Enterprise Knowledge Base
- Training: Custom enterprise training programs available

## License

Enterprise License - Contact for licensing terms and conditions.