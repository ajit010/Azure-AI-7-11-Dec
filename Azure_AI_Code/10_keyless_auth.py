# Invoke The Foundry Models without an API Key

import os

from dotenv import load_dotenv


from azure.identity import (
    AzureCliCredential,
    get_bearer_token_provider
)

from openai import OpenAI

load_dotenv()

credential = AzureCliCredential()

token_provider = get_bearer_token_provider(
    credential,
    "https://ai.azure.com/.default"
)


client = OpenAI(
    base_url=os.environ[
        "FOUNDRY_RESOURCE_ENDPOINT"
    ].rstrip("/")+"/openai/v1",

    api_key=token_provider
)

response = client.chat.completions.create(
    model=os.environ["CHAT_DEPLOYMENT"],
    messages=[
        {
            "role": "user",
            "content": (
                "Explain the difference between"
                "authentication and authorization?"
            )
        }
    ],
    max_completion_tokens=10000

)

print(response.choices[0].message.content)