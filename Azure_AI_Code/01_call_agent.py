## Invoke the UI-created agent to answer a question about performance appraisals.

import os

from dotenv import load_dotenv

from common import create_agent, ask_agent

load_dotenv()

answer = ask_agent(
    os.environ["SUPPORT_AGENT"],
    "Explain the HTTP 503 error and how to resolve it.")

print(f"Answer: {answer}")

