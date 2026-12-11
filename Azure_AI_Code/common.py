## Creating a Module named common.py to hold the common code for creating and asking agents
## Contains Project client initialization, agent creation, and asking agents for responses

import os

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

load_dotenv()

credential = DefaultAzureCredential()

project = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=credential
)

MODEL = os.environ["CHAT_DEPLOYMENT"]


def create_agent(name, instructions, tools=None):

    definition = {
        "model": MODEL,
        "instructions": instructions
    }

    if tools is not None:
        definition["tools"] = tools

    agent = project.agents.create_version(
        agent_name=name,
        definition=PromptAgentDefinition(**definition)
    )

    print(
        f"Agent: {agent.name}, "
        f"Version: {agent.version}"
    )

    return agent


def ask_agent(name, question):

    client = project.get_openai_client(
        agent_name=name
    )

    conversation = client.conversations.create()

    response = client.responses.create(
        conversation=conversation.id,
        input=question
    )

    return response.output_text