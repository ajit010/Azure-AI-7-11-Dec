## Image Tagging Demo

from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
from azure.ai.vision.imageanalysis import ImageAnalysisClient
import json

endpoint = "https://vision4030.cognitiveservices.azure.com/"
api_key = ""

client = ImageAnalysisClient(endpoint=endpoint, credential=AzureKeyCredential(api_key))

with open("img1.jpg", "rb") as image_file:

    image = image_file.read()

    response = client.analyze(image_data=image,visual_features=[VisualFeatures.Tags])

    print("Image Tags:")
    print(json.dumps(response.as_dict(), indent=4))