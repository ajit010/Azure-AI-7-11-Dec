## Creating the Orchestration Workflow

import os
import json

from common import ask_agent
from health_tools import get_application_health
from incident_tools import create_incident


def run_workflow(application):

    # Step 1: Obtain deterministic health data

    health = get_application_health(application)

    print("\nSTEP 1: Application health")
    print(json.dumps(health, indent=2))

    if health["status"] == "UNKNOWN":

        print("Unknown application. Workflow stopped.")
        return

    if health["status"] == "HEALTHY":

        print("Application healthy. No incident required.")
        return

    if health["status"] != "UNHEALTHY":

        print("Unexpected status. Workflow stopped.")
        return

    # Step 2: Invoke the knowledge agent

    print("\nSTEP 2: Retrieve enterprise knowledge")

    knowledge = ask_agent(
        os.environ["KNOWLEDGE_AGENT"],
        "Retrieve the company HTTP 503 troubleshooting "
        "runbook and P1 incident acknowledgement policy."
    )

    print(knowledge)

    if not knowledge.strip():

        print("No knowledge returned. Workflow stopped.")
        return

    # Step 3: Invoke the incident agent

    print("\nSTEP 3: Prepare incident draft")

    prompt = f"""
Prepare an incident draft using the supplied evidence.

HEALTH EVIDENCE:
{json.dumps(health)}

ENTERPRISE KNOWLEDGE:
{knowledge}

Do not claim that any changes were performed.
Do not invent missing evidence.
"""

    draft = ask_agent(
        os.environ["INCIDENT_AGENT"],
        prompt
    )

    if not draft.strip():

        print("Empty draft. Workflow stopped.")
        return

    print(draft)

    # Step 4: Human approval

    print("\nSTEP 4: Human approval")

    approval = input(
        "Create this incident? (yes/no): "
    ).strip().lower()

    if approval != "yes":

        print("Approval denied. No incident created.")
        return

    # Step 5: Deterministic execution

    print("\nSTEP 5: Create incident")

    incident = create_incident(
        application,
        draft
    )

    print(json.dumps(incident, indent=2))


if __name__ == "__main__":

    application = input(
        "Application name: "
    ).strip().lower()

    run_workflow(application)