## OPEN SOURCE
from langchain_huggingface import HuggingFaceEmbeddings
import os

# os.environ['HF_HOME'] = 'D:/New folder/huggingface_cache'
# os.environ['TRANSFORMERS_CACHE'] = 'D:/New folder/huggingface_cache'
# Set the Hugging Face cache directory BEFORE importing anything
os.environ['HF_HOME'] = 'D:/New folder/huggingface_cache'
os.environ['TRANSFORMERS_CACHE'] = 'D:/New folder/huggingface_cache'
os.environ['SENTENCE_TRANSFORMERS_HOME'] = 'D:/New folder/huggingface_cache'

embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
                            

documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France"
]
vector = embedding.embed_documents(documents)

print(str(vector))