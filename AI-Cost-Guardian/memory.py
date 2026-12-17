
import json
from pathlib import Path

from dotenv import dotenv_values
from hindsight_client import Hindsight


# 1. LOAD CONFIGURATION

env_path = Path(__file__).resolve().parent / ".env"
config = dotenv_values(env_path)

HINDSIGHT_API_KEY = config.get("HINDSIGHT_API_KEY")
HINDSIGHT_BASE_URL = config.get("HINDSIGHT_BASE_URL")
HINDSIGHT_BANK_ID = config.get("HINDSIGHT_BANK_ID")

client = None


# 2. INITIALIZE HINDSIGHT

def initialize_memory():
    global client

    if not HINDSIGHT_API_KEY:
        raise ValueError("Hindsight API key is missing.")

    if not HINDSIGHT_BASE_URL:
        raise ValueError("Hindsight base URL is missing.")

    if not HINDSIGHT_BANK_ID:
        raise ValueError("Hindsight bank ID is missing.")

    if client is None:
        client = Hindsight(
            base_url=HINDSIGHT_BASE_URL,
            api_key=HINDSIGHT_API_KEY
        )

    return client


# 3. REMEMBER AN INCIDENT

def remember_incident(incident: dict):
    if not isinstance(incident, dict):
        raise TypeError("Incident must be a dictionary.")

    if not incident.get("incident_type"):
        raise ValueError("Cannot store an incident without an incident_type.")

    hindsight = initialize_memory()

    incident_content = json.dumps(incident, indent=2, default=str)

    metadata = {
        "incident_type": str(incident.get("incident_type", "unknown")),
        "provider": str(incident.get("provider", "unknown")),
        "project": str(incident.get("project", "unknown")),
        "agent_id": str(incident.get("agent_id", "unknown")),
        "status": str(incident.get("status", "unknown"))
    }

    result = hindsight.retain(
        bank_id=HINDSIGHT_BANK_ID,
        content=incident_content,
        context="AI Cost Guardian detected and recorded this AI/API cost incident.",
        metadata=metadata,
        tags=["ai-cost-guardian", "incident"]
    )

    return result


# 4. RECALL PREVIOUS INCIDENTS

def recall_incidents(query: str, max_tokens: int = 4096):
    if not query or not query.strip():
        raise ValueError("Recall query cannot be empty.")

    hindsight = initialize_memory()

    result = hindsight.recall(
        bank_id=HINDSIGHT_BANK_ID,
        query=query,
        max_tokens=max_tokens
    )

    memories = []

    for memory in result.results:
        memories.append({
            "text": memory.text,
            "type": memory.type
        })

    return memories


# 5. CLOSE HINDSIGHT CONNECTION

def close_memory():
    global client

    if client is not None:
        client.close()
        client = None
