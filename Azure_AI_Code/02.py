from openai import AzureOpenAI
from dotenv import load_dotenv
import os
import base64

load_dotenv()

client = AzureOpenAI(
    api_version="2024-02-01",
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

image_base64 = response.data[0].b64_json
image_bytes = base64.b64decode(image_base64)

with open("img2.png", "wb") as f:
    f.write(image_bytes)

print("Image saved as img2.png")