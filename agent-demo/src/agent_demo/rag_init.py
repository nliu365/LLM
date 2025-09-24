from langchain.schema import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_enterprise_document(file_path):
    """Load enterprise document content from Markdown file with error handling"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print(f"Error: Document file {file_path} not found")
        return None
    except Exception as e:
        print(f"Error loading document: {e}")
        return None


def initialize_knowledge_vector_store():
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

    # Load enterprise documentation
    handbook_content = load_enterprise_document("./resources/employee_handbook.md")
    if not handbook_content:
        print("Failed to load enterprise documentation")
        return

    # Create document objects for enterprise knowledge base
    documents = [Document(page_content=handbook_content, metadata={"source": "enterprise_policies", "type": "hr_handbook", "version": "2025"})]
    print(f"Successfully loaded {len(documents)} enterprise documents")
    print("Document metadata:", documents[0].metadata)

    # Text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50,
        length_function=len
    )
    # Split documents
    split_docs = text_splitter.split_documents(documents)
    print(f"Document split into {len(split_docs)} chunks")
    for doc in split_docs:
        print("-" * 60)
        print(doc)

    # Create vector store
    vectorstore = get_vector_store()

    ids = ['id' + str(i + 1) for i in range(len(split_docs))]
    vectorstore.add_documents(split_docs, ids=ids)
    print('Storage to vector database completed')

    print('Verifying vector database')
    all_data = vectorstore.get(
        include=['embeddings', 'documents', 'metadatas']  # Specify fields to include
    )
    for i in range(len(all_data['documents'])):
        print("=" * 60)
        print(all_data['documents'][i])
        print(all_data['embeddings'][i])


if __name__ == "__main__":
    # Initialize enterprise knowledge base
    build_enterprise_knowledge_base()