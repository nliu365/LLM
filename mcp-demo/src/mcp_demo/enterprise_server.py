from fastmcp import FastMCP
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

enterprise_knowledge_server = FastMCP(
    name='enterprise_knowledge_server',
    instructions='Enterprise knowledge integration service providing comprehensive access to company policies, procedures, and guidelines. Covers HR policies, financial procedures, operational guidelines, compliance requirements, and best practices.')

@enterprise_knowledge_server.tool(name='enterprise_search')
def enterprise_knowledge_search(query: str):
    """Advanced enterprise knowledge search providing comprehensive access to company documentation, policies, and procedures."""
    print('Enterprise knowledge server query: ' + query)
    vectorstore = initialize_enterprise_vector_store()
    search_results = vectorstore.similarity_search(
        query=query,
        k=3
    )
    print('Search results:', search_results)
    return search_results


def initialize_enterprise_vector_store():
    # Initialize enterprise-grade embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-zh-v1.5",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )

    # Create enterprise knowledge vector store
    vectorstore = Chroma(
        collection_name='enterprise_knowledge_base',
        embedding_function=embeddings,
        persist_directory='./chroma_db'
    )
    return vectorstore

if __name__ == '__main__':
    enterprise_knowledge_server.run(
        transport='streamable-http',
        host='0.0.0.0',
        port=8080,
        log_level='debug',
        path='/streamable'
    )