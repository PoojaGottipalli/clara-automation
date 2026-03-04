import re


def extract_updates(text):
    updates = {}

    hours_match = re.search(r"Business hours are actually (.+?)\.", text)
    if hours_match:
        updates["business_hours"] = {"raw_text": hours_match.group(1)}

    timeout_match = re.search(r"Transfer timeout should be (\d+) seconds", text)
    if timeout_match:
        updates["call_transfer_rules"] = {
            "timeout_seconds": int(timeout_match.group(1))
        }

    routing_match = re.search(r"Emergency sprinkler calls must go directly to (.+?)\.", text)
    if routing_match:
        updates["emergency_routing_rules"] = {
            "rule": routing_match.group(1)
        }

    return updates