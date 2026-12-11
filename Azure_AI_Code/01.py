import os
from openai import AzureOpenAI
from dotenv import load_dotenv
import base64

load_dotenv()

client = AzureOpenAI(
    api_version="2024-12-01",
    azure_endpoint="https://ajit-mxcvdxti-eastus2.cognitiveservices.azure.com/",
    api_key=os.getenv("AZURE_AI_KEY")
)


response = client.images.generate(
    model="gpt-image-1.5",
    prompt="A beautiful sunset over the mountains, with a river flowing through the valley.",
    size="1024x1024",
    n=1,
    quality="medium"

)