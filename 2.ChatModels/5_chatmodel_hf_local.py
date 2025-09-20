## HERE WE ARE DOWNLOAD THAT MODEL LOCALLY ON OUR SYSTEM
## NOTE: IT REQUIRE A GOOD HARDWARE SYSTEM

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os

## CAHNGING THE DOWNLOADING LOCATION FROM THE DEFAULT 'C' DRIVE TO DRIVE 'D'
os.environ['HF_HOME'] = 'D:/New folder/huggingface_cache'

llm = HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=100
    )
)
model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India")

print(result.content)