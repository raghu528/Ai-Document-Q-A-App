import numpy as np

documents = []

def embed_text(text):
    return np.random.rand(10).tolist()

def add_document(text):
    documents.append(text)

def search(query, k=1):
    if len(documents) == 0:
        return ["No documents uploaded yet"]

    return documents[:k]
