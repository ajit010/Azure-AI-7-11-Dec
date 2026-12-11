## Agent Memory Example 
## Demonstrates how to create an agent with memory and ask it questions in a conversation.

import os

from dotenv import load_dotenv
from common import project

load_dotenv()

client = project.get_openai_client(
    agent_name=os.environ["SUPPORT_AGENT"]
)

conversation = client.conversations.create()

print(f"Conversation ID: {conversation.id}")

while True:
    question = input("Ask a question (or type 'exit' to quit): ")
    if question.lower() == "exit":
        break

    if not question.strip():
        print("Please enter a valid question.")
        continue

    response = client.responses.create(
        conversation=conversation.id,
        input=question
    )

    print(f"Answer: {response.output_text}")
   