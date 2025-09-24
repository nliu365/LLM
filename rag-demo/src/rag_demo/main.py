from langchain.schema import Document
from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from env_utils import get_llm


def load_document_from_markdown(file_path):
    """Load document content from Markdown file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content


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
    handbook_content = load_document_from_markdown("./employee_handbook.md")

    # Create document objects - split the entire content into multiple documents
    documents = [Document(page_content=handbook_content, metadata={"source": "employee_handbook"})]
    print(f"Loaded {len(documents)} Documents")
    print(documents)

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

    # Initialize enterprise vector store
    vectorstore = initialize_knowledge_vector_store()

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


def ask_without_rag(llm, question):
    """Ask the large language model directly (without RAG)"""
    prompt = PromptTemplate.from_template("Please answer the following question: {question}")
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"question": question})
    return response


def ask_with_rag(llm, question):
    """Ask the large language model using RAG (step-by-step demonstration)"""

    # 1. Search for similar documents in the enterprise knowledge base
    vectorstore = initialize_knowledge_vector_store()
    similar_docs = vectorstore.similarity_search(question, k=3)

    # for i, doc in enumerate(similar_docs, 1):
    #     print(f"   Document {i}:")
    #     print(f"   Content: {doc.page_content[:150]}...")  # Show only first 150 characters

    # 2. Build context prompt template
    context = "\n".join([f"Document {i + 1}: {doc.page_content}" for i, doc in enumerate(similar_docs)])
    prompt = PromptTemplate.from_template(f"""
    Please answer the user's question based on the following enterprise document content. If there is no relevant information in the documents, please clearly state "Based on existing regulations, I could not find relevant information."
【Enterprise Document Content】:{context}
【User Question】:{question}""")

    # 3. Ask the large language model and get the answer:
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"question": question})
    return response


def query_enterprise_knowledge():
    # Enterprise knowledge test scenarios
    QUESTIONS = [
        "How many days of annual leave does our company offer?",
        "I'm going on a business trip to Shanghai, what's the accommodation reimbursement limit?",
        "What's the deadline for submitting reimbursements?",
        "How long is the probation period?",
        "How many days of sick leave are available?"
    ]

    llm = get_llm()

    # Test both methods for each question
    for i, question in enumerate(QUESTIONS, 1):
        print("*" * 80)
        print(f"{i}. Question: {question}")

        # Answer without RAG
        print("-" * 20 + "Answer without RAG" + "-" * 20)
        response_without_rag = ask_without_rag(llm, question)
        print(f"   {response_without_rag}")

        # Answer with RAG
        print("-" * 20 + "Answer with RAG" + "-" * 20)
        response_with_rag = ask_with_rag(llm, question)
        print(f"   {response_with_rag}")


if __name__ == "__main__":
    # Initialize enterprise knowledge base
    build_enterprise_knowledge_base()
    # Process enterprise queries
    query_enterprise_knowledge()
