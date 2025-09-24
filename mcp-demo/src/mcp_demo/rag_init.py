from langchain.schema import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_document_from_markdown(file_path):
    """Load document content from Markdown file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content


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


def build_enterprise_knowledge_base():
    """Enterprise knowledge base construction: document ingestion, processing, and vectorization"""

    # Load document
    handbook_content = load_document_from_markdown("./resources/employee_handbook.md")

    # Create document objects for enterprise knowledge base
    documents = [Document(page_content=handbook_content, metadata={"source": "enterprise_policies", "type": "hr_handbook", "version": "2025"})]
    print(f"Successfully loaded {len(documents)} enterprise documents")
    print("Document metadata:", documents[0].metadata)

    # Configure intelligent text processing
    text_processor = RecursiveCharacterTextSplitter(
        chunk_size=300,  # Increased for better context
        chunk_overlap=75,  # Enhanced overlap for continuity
        length_function=len
    )
    # Process documents into semantic chunks
    processed_documents = text_processor.split_documents(documents)
    print(f"Enterprise documents processed into {len(processed_documents)} semantic chunks")
    for i, doc in enumerate(processed_documents[:3]):  # Show first 3 chunks
        print(f"Chunk {i+1}:")
        print("-" * 60)
        print(doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content)

    # Initialize enterprise vector store
    vectorstore = initialize_enterprise_vector_store()

    # Generate unique identifiers for enterprise documents
    document_ids = ['enterprise_doc_' + str(i + 1) for i in range(len(processed_documents))]
    vectorstore.add_documents(processed_documents, ids=document_ids)
    print('Enterprise knowledge base construction completed successfully')

    print('Validating enterprise knowledge base integrity')
    knowledge_validation = vectorstore.get(
        include=['embeddings', 'documents', 'metadatas']
    )
    print(f'Knowledge base contains {len(knowledge_validation["documents"])} indexed documents')
    print('Sample knowledge base entry:')
    if knowledge_validation['documents']:
        print("=" * 60)
        print(knowledge_validation['documents'][0][:200] + '...' if len(knowledge_validation['documents'][0]) > 200 else knowledge_validation['documents'][0])
        print(f'Embedding dimensions: {len(knowledge_validation["embeddings"][0])}')


if __name__ == "__main__":
    # Initialize enterprise knowledge base
    build_enterprise_knowledge_base()