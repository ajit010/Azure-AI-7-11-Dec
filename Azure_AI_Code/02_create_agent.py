## Create a new agent with specific instructions and ask it a question.

from common import create_agent, ask_agent


name = "python-agent"

create_agent(
    name=name,
    instructions=(
        "You are an Azure techincal support assistant."
        "Explain Technical concepts in simple terms and provide examples when possible."
    )
)


print(
    ask_agent(
        name,
        "Explain Azure AI search in three points"
    )
)