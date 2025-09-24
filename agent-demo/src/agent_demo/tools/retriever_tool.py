from langchain_chroma import Chroma
from langchain_core.tools import create_retriever_tool
from langchain_huggingface import HuggingFaceEmbeddings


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


# Initialize enterprise knowledge base
document_store = initialize_enterprise_vector_store()
document_retriever = document_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3})

# Create enterprise document search tool
document_search_tool = create_retriever_tool(
    document_retriever,
    'enterprise_document_search',
    'Search enterprise knowledge base for policy information, procedures, and guidelines covering: HR policies, travel and expense procedures, employee benefits, performance management, compliance requirements, and operational procedures.'
)