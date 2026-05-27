#!/usr/bin/env python3
"""Cash reconciliation — compare expected vs counted."""
import json, sys

def reconcile(data):
    expected = data["expected"]
    counted = data["counted"]
    variance = counted - expected
    status = "balanced" if variance == 0 else "over" if variance > 0 else "short"
    return {
        "expected": expected,
        "counted": counted,
        "variance": variance,
        "status": status,
        "action": "None" if abs(variance) < 100 else "Investigate" if abs(variance) < 500 else "Escalate to manager"
    }

if __name__ == "__main__":
    print(json.dumps(reconcile(json.loads(sys.argv[1])), indent=2))
