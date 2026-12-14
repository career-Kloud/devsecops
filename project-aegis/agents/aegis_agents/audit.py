import json
import logging
from datetime import datetime, timezone

logger = logging.getLogger("aegis.audit")

def record_event(actor: str, action: str, outcome: str, target: str):
    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "actor": actor,
        "action": action,
        "outcome": outcome,
        "target": target
    }
    logger.info("audit_event %s", json.dumps(event, sort_keys=True))
    return event
