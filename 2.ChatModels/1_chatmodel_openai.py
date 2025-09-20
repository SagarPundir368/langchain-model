## OUR CODE IS CORRECT ONLY THING IS TO JUST PURCHASE THE OPENAI API THAT'S WE GET THE ERROR

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
model = ChatOpenAI(model='gpt-4o',temperature=0,max_completion_tokens=10)

result = model.invoke("Write a 5 line poem on cricket")

print(result.content)