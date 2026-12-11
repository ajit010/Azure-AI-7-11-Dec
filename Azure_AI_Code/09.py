## Detect Harmful Content in Text

from azure.ai.contentsafety import ContentSafetyClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.contentsafety.models import AnalyzeImageOptions, AnalyzeTextOptions, ImageData

endpoint = "https://contentsafety500.cognitiveservices.azure.com/"
api_key = ""

client = ContentSafetyClient(endpoint=endpoint, credential=AzureKeyCredential(api_key))

with open("img1.jpg", "rb") as image_file:
    request = AnalyzeImageOptions(image=ImageData(content=image_file.read()))

response = client.analyze_image(request)

print("Content Safety Analysis Result:", response)
