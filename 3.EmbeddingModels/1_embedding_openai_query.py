## TO RUN THIS CODE WE HAVE TO PURCHASE THE OPENAI API OTHERWISE WE END UP WITH AN ERROR

from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)

result = embedding.embed_query("Delhi is the capital of India")

print(str(result))