## Health Agent Demonstration

import os
import json

from azure.ai.projects.models import FunctionTool

from common import create_agent, project
from health_tools import get_application_health


agent_name = os.environ["TOOL_AGENT"]

health_tool = FunctionTool(
    name="get_application_health",
    description=(
        "Retrieve the current health status "
        "of an enterprise application."
    ),
    parameters={
        "type": "object",
        "properties": {
            "application": {
                "type": "string",
                "description": "Application name"
            }
        },
        "required": ["application"],
        "additionalProperties": False
    },
    strict=True
)


create_agent(
    name=agent_name,
    instructions=(
        "You are an application health assistant. "
        "Always use get_application_health when "
        "asked about current application health. "
        "Never invent health information. "
        "Explain results clearly. "
        "You cannot modify applications."
    ),
    tools=[health_tool]
)


client = project.get_openai_client(
    agent_name=agent_name
)

conversation = client.conversations.create()

question = input("Question: ").strip()

response = client.responses.create(
    conversation=conversation.id,
    input=question
)


for _ in range(5):

    calls = [
        item for item in response.output
        if item.type == "function_call"
    ]

    if not calls:
        print("\nFinal response:")
        print(response.output_text)
        break

    outputs = []

    for call in calls:

        print("\nTool requested:", call.name)
        print("Arguments:", call.arguments)

        try:
            arguments = json.loads(call.arguments)

            if call.name != "get_application_health":
                raise ValueError("Unknown tool")

            if (
                not isinstance(arguments, dict)
                or set(arguments) != {"application"}
                or not isinstance(
                    arguments["application"], str
                )
            ):
                raise ValueError("Invalid arguments")

            result = get_application_health(
                **arguments
            )

        except (ValueError, TypeError) as error:
            result = {"error": str(error)}

        print("Tool result:", result)

        outputs.append({
            "type": "function_call_output",
            "call_id": call.call_id,
            "output": json.dumps(result)
        })

    response = client.responses.create(
        conversation=conversation.id,
        input=outputs
    )

else:
    raise RuntimeError("Tool call limit reached")