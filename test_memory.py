
from gatekeeper import check_request, reset
from memory import initialize_memory, remember_incident, recall_incidents, close_memory

request = {
    "provider": "OpenAI",
    "model": "gpt-4o",
    "project": "Support-Bot",
    "user": "integration_test",
    "agent_id": "test-agent",
    "trace_id": "integration-loop",
    "deploy_version": "v1.0",
    "tokens": 1200,
    "cost_usd": 0.05
}

try:
    initialize_memory()
    reset()

    print("Testing Gatekeeper and Hindsight integration...\n")

    for step in range(1, 7):
        result = check_request(request)

        print(
            f"Step {step}: {result['status']} | "
            f"Incident: {result['incident_type']}"
        )

        if result["record"]["incident_type"] is not None:
            remember_incident(result["record"])
            print("  Incident saved to Hindsight.")

    print("\nRetrieving stored incidents...")

    memories = recall_incidents(
        "Previous runaway loop incidents involving test-agent"
    )

    for item in memories:
        print("-", item["text"])

    print(f"\nTotal memories retrieved: {len(memories)}")

finally:
    close_memory()
