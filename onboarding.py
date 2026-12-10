
import json
from pathlib import Path

POLICY_PATH = Path(__file__).with_name("policy.json")

def load_policy():
    with POLICY_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)

def generate_checklist(role, department, joining_date):
    """Create a simple role-specific checklist from the local sample policy."""
    policy = load_policy()
    role_tasks = policy["roles"].get(role, [])
    checklist = policy["common_tasks"] + role_tasks
    return {
        "role": role,
        "department": department,
        "joining_date": joining_date,
        "checklist": checklist
    }
