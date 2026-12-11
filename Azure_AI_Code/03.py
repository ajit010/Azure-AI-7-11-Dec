# Build a conversational chatbot gpt-4.1-mini with Azure OpenAI and Python


import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://ajit-mxcvdxti-eastus2.cognitiveservices.azure.com/",
    api_key=os.getenv("AZURE_AI_KEY")
)

messages = [
    {
        "role": "system",
        "content": "You are a helpful Azure IT Support specialist."
    }
]

print("Welcome to the Azure IT Support Chatbot! Type 'exit' to quit.")
print("You can ask questions about Azure services, troubleshooting, and best practices.")

while True:
    question = input("\nUser: ")
    if question.lower().strip() == "exit":
        break

    messages.append({"role": "user", "content": question})

    response = client.chat.completions.create(
        messages=messages,
        model="gpt-4.1-mini",
        max_completion_tokens=200,
        temperature=0.7
    )

    answer = response.choices[0].message.content

    messages.append({"role": "assistant", "content": answer})

    print(f"Assistant: {answer}")