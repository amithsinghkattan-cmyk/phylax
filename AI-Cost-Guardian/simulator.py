"""Person 4: fake normal and buggy AI requests."""
import random
import uuid


def _request(**changes):
    request = {
        "provider": "OpenAI", "model": "gpt-4o", "project": "Support-Bot",
        "user": "demo@company.com", "agent_id": "refund-agent",
        "trace_id": f"run_{uuid.uuid4().hex[:8]}", "deploy_version": "v2.3",
        "tokens": random.randint(400, 1500),
        "cost_usd": round(random.uniform(0.03, 0.08), 3),
    }
    request.update(changes)
    return request


def normal_traffic(count=8):
    return [_request() for _ in range(count)]


def runaway_loop(count=7):
    trace = f"loop_{uuid.uuid4().hex[:6]}"
    return [_request(trace_id=trace, cost_usd=0.25) for _ in range(count)]


def bad_deploy(count=3):
    return [_request(deploy_version="v2.4-buggy", tokens=18000, cost_usd=0.65) for _ in range(count)]


def budget_burst(count=10):
    return [_request(project="Marketing-AI", agent_id="campaign-agent", tokens=30000, cost_usd=1.0)
            for _ in range(count)]


SCENARIOS = {
    "Normal traffic": normal_traffic,
    "Runaway loop": runaway_loop,
    "Bad deploy": bad_deploy,
    "Budget burst": budget_burst,
}

if __name__ == "__main__":
    from gatekeeper import check_request
    for name, make in SCENARIOS.items():
        print(f"\n{name}")
        for request in make():
            result = check_request(request)
            print(f"  {result['status']:<10} {result['reason']}")
