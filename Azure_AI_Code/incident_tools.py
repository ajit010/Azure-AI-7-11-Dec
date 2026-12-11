import json
import uuid

from pathlib import Path
from datetime import datetime, timezone


def create_incident(application, draft):

    incident = {
        "incident_id": "INC-" + uuid.uuid4().hex[:8],
        "application": application,
        "description": draft,
        "status": "OPEN",
        "created_at": datetime.now(
            timezone.utc
        ).isoformat()
    }

    with Path("incidents.jsonl").open(
        "a", encoding="utf-8"
    ) as file:

        file.write(json.dumps(incident) + "\n")

    return incident