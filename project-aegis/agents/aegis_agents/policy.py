from dataclasses import dataclass

@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str

READ_ONLY_TOOLS = {"get_pipeline_status", "get_security_findings"}
PROPOSAL_TOOLS = {"create_remediation_proposal"}

def authorise(tool_name: str, environment: str, role: str) -> Decision:
    if tool_name in READ_ONLY_TOOLS and role in {"engineer", "security", "auditor", "agent"}:
        return Decision(True, "read-only operation permitted")
    if tool_name in PROPOSAL_TOOLS and role in {"engineer", "security", "agent"}:
        return Decision(True, "proposal creation permitted; human review required")
    return Decision(False, "operation not permitted by AEGIS policy")
