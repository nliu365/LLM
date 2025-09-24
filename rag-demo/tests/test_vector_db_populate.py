import sys
import os
sys.path.append('src/rag_simple')
from main import save_to_vector
print('Creating vector database...')
save_to_vector()
print('Vector database created successfully!')