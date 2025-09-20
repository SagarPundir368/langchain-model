from langchain_huggingface import HuggingFaceEmbeddings
import os
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Tell Hugging Face / sentence-transformers where the model is
os.environ['SENTENCE_TRANSFORMERS_HOME'] = 'D:/New folder/huggingface_cache'

# Load embeddings from the locally downloaded model
embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

# Example text
documents = [
    "I love programming in Python, it's syntax is simple but it has multi-powers act like an alrounder from app dev, web dev and king in the field of AI such a complete language",
    "Artificial Intelligence is fascinating",
    "Java is known for it's robustness and at the same time gives good speed but in terms of syntax it's difficult than python",
    "Javascript a well_known language for the web dev area due to it's extra library like python has.",
    "Python is a snake which is too dangerous for humans and it's eating process it vague it swallow complete body"
]

query = "Tell me about python language"

# Get embeddings
doc_embeddings = embedding.embed_documents(documents)
query_embeddings = embedding.embed_query(query)

scores = cosine_similarity([query_embeddings],doc_embeddings)[0]

index, score = sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("similarity score is:", score)