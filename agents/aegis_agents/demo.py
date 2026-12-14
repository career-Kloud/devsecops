from .pipeline import Incident, analyse
from .policy import authorise
from .audit import record_event

def main():
    incident = Incident("BUILD-100", "Terraform authentication failed", "production")
    result = analyse(incident)
    decision = authorise("create_remediation_proposal", "production", "agent")
    record_event("aegis-agent", "analyse_pipeline", "success", incident.pipeline_id)
    print({"analysis": result, "policy": decision,
           "next_step": "human approval required; no production action executed"})

if __name__ == "__main__":
    main()
