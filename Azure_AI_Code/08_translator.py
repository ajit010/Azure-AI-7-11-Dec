## Call Translator Text API to translate text from English to Hindi and French

import os
import requests

from dotenv import load_dotenv

load_dotenv()

endpoint = os.environ[
    "TRANSLATOR_ENDPOINT"
].rstrip("/")

response = requests.post(
    endpoint + "/translate",

    params={
        "api-version": "3.0",
        "from": "en",
        "to": ["hi", "fr"]
    },

    headers={
        "Ocp-Apim-Subscription-Key":
            os.environ["TRANSLATOR_KEY"],

        "Ocp-Apim-Subscription-Region":
            os.environ["TRANSLATOR_REGION"],

        "Content-Type": "application/json"
    },

    json=[
        {
            "Text": (
                "The inventory application is unavailable. "
                "The technical team is investigating the issue."
            )
        }
    ],

    timeout=60
)

print("HTTP Status:", response.status_code)

response.raise_for_status()

for document in response.json():

    for translation in document["translations"]:

        print(
            translation["to"],
            ":",
            translation["text"]
        )