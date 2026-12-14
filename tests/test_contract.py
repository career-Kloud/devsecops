from aegis_agents.pipeline import Incident, analyse

def test_agent_output_contract():
    result = analyse(Incident("BUILD-99", "unknown issue", "staging"))
    assert result.classification
    assert result.risk in {"low", "medium", "high", "critical"}
    assert isinstance(result.requires_approval, bool)
