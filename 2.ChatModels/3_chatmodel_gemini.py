## TO RUN THIS CODE WE HAVE TO PURCHASE THE GOOGLE GEMINI API OTHERWISE WE END UP WITH AN ERROR

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-1.5-pro')

result = model.invoke("What is the capital of india")

print(result.content)
