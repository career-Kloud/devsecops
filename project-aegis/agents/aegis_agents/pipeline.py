from dataclasses import dataclass
from typing import Literal

@dataclass(frozen=True)
class Incident:
    pipeline_id: str
    error_message: str
    environment: str

@dataclass(frozen=True)
class Analysis:
    classification: str
    recommendation: str
    risk: Literal["low", "medium", "high", "critical"]
    requires_approval: bool

def analyse(incident: Incident) -> Analysis:
    message = incident.error_message.lower()
    if "authentication" in message or "unauthorized" in message:
        return Analysis("IDENTITY_FAILURE",
            "Check federated credential subject, audience, issuer and scoped RBAC.",
            "medium", incident.environment == "production")
    if "terraform" in message or "plan" in message:
        return Analysis("INFRASTRUCTURE_FAILURE",
            "Inspect plan output, provider diagnostics and dependency graph. Do not apply automatically.",
            "high", True)
    if "imagepullbackoff" in message:
        return Analysis("IMAGE_PULL_FAILURE",
            "Verify immutable image reference, registry reachability and pull identity.",
            "medium", incident.environment == "production")
    if "test" in message or "pytest" in message:
        return Analysis("TEST_FAILURE",
            "Reproduce in an isolated workspace, inspect failing assertion and propose a tested patch.",
            "low", False)
    return Analysis("UNKNOWN",
        "Collect relevant logs and escalate to the owning engineering team.",
        "high", True)
