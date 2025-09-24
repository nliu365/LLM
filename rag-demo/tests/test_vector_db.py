import sys
import os
sys.path.append('src/rag_simple')
from main import get_vector_store
vectorstore = get_vector_store()
all_data = vectorstore.get(include=['documents', 'metadatas'])
print(f"Number of documents in vector DB: {len(all_data['documents'])}")
for i, doc in enumerate(all_data["documents"][:3]):
    print(f'Document {i+1}: {doc[:100]}...')
    print(f"Metadata: {all_data['metadatas'][i]}")
    print('---')