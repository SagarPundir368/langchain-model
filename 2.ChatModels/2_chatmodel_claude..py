## TO RUN THIS CODE WE HAVE TO PURCHASE THE ANTHROPIC CLAUDE API OTHERWISE WE END UP WITH AN ERROR

from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model='claude-3.5-sonnet-20241022')

result = model.invoke("What is the capital of india")

print(result.content)
