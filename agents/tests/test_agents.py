from aegis_agents.pipeline import Incident, analyse
from aegis_agents.policy import authorise

def test_terraform_failure_requires_approval():
    result = analyse(Incident("BUILD-1", "terraform apply failed", "production"))
    assert result.classification == "INFRASTRUCTURE_FAILURE"
    assert result.requires_approval is True

def test_image_pull_classification():
    result = analyse(Incident("BUILD-2", "ImagePullBackOff", "dev"))
    assert result.classification == "IMAGE_PULL_FAILURE"

def test_read_only_agent_permission():
    assert authorise("get_pipeline_status", "production", "agent").allowed

def test_production_apply_not_allowed():
    assert not authorise("terraform_apply", "production", "agent").allowed
