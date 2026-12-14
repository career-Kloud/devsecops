import json
from mcp.server.fastmcp import FastMCP
from aegis_agents.pipeline import Incident, analyse
from aegis_agents.policy import authorise
from aegis_agents.audit import record_event

mcp = FastMCP("AEGIS DevSecOps Tools")

@mcp.tool()
def get_pipeline_status(pipeline_id: str) -> dict:
    """Return demo pipeline status. Replace the adapter with an authenticated CI API client."""
    if not pipeline_id.startswith("BUILD-"):
        raise ValueError("pipeline_id must use BUILD- prefix")
    record_event("mcp-user", "get_pipeline_status", "success", pipeline_id)
    return {"pipeline_id": pipeline_id, "status": "FAILED", "environment": "dev"}

@mcp.tool()
def analyse_pipeline_failure(pipeline_id: str, error_message: str, environment: str) -> dict:
    """Classify a failure and return a recommendation; this tool does not change systems."""
    if environment not in {"dev", "staging", "production"}:
        raise ValueError("invalid environment")
    result = analyse(Incident(pipeline_id, error_message[:4000], environment))
    record_event("aegis-agent", "analyse_pipeline_failure", "success", pipeline_id)
    return result.__dict__

@mcp.tool()
def get_security_findings(application: str) -> dict:
    """Return demonstration findings; connect to an authenticated scanner API for real data."""
    if not application or len(application) > 100:
        raise ValueError("invalid application")
    record_event("mcp-user", "get_security_findings", "success", application)
    return {"application": application, "critical": 0, "high": 2, "medium": 4,
            "source": "DEMO_DATA"}

@mcp.tool()
def create_remediation_proposal(finding_id: str, recommendation: str, role: str = "engineer") -> dict:
    """Create a proposal record only. It cannot merge, deploy or apply infrastructure."""
    decision = authorise("create_remediation_proposal", "dev", role)
    if not decision.allowed:
        record_event(role, "create_remediation_proposal", "denied", finding_id)
        raise PermissionError(decision.reason)
    if not finding_id.startswith("VULN-"):
        raise ValueError("finding_id must use VULN- prefix")
    if not recommendation.strip() or len(recommendation) > 2000:
        raise ValueError("recommendation must contain 1-2000 characters")
    record_event(role, "create_remediation_proposal", "proposal_created", finding_id)
    return {"status": "PROPOSAL_CREATED", "finding_id": finding_id,
            "recommendation": recommendation, "human_review_required": True}

if __name__ == "__main__":
    mcp.run()
