import os
from openai import AzureOpenAI
from dotenv import load_dotenv  

## Load Creds from env file
load_dotenv()


# Initialize the OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_AI_KEY"),
    azure_endpoint="https://ajit-mxcvdxti-eastus2.cognitiveservices.azure.com/",
    api_version="2024-02-01"

)

# Input text
text = "Artificial Intelligence is transforming the world ..."

# Generate embedinng

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=text,
    
)

## Extract embedding vector
embedding = response.data[0].embedding

## Print Result

print("Input text: ", text)
print("Embedding: ", embedding)
print("Embedding length: ", len(embedding))
