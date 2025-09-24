#!/bin/bash

# Script to run the RAG project with the virtual environment
# Usage: ./run_with_venv.sh

# Navigate to the script directory
cd "$(dirname "$0")"

# Activate the virtual environment
source ../.venv/bin/activate

# Run the RAG project
python src/rag_simple/main.py
