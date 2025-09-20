## OUR CODE IS CORRECT ONLY THING IS TO JUST PURCHASE THE OPENAI API THAT'S WE GET THE ERROR

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-1.5-pro')

result = model.invoke("What is the capital of india")

print(result.content)
