import subiectus_core
import os

# Ensure the policy file is in the right place for the engine to find
if not os.path.exists("policies"):
    os.makedirs("policies")

# Create a dummy policy if it doesn't exist
with open("policies/policy.json", "w") as f:
    f.write('{"rules": [{"action_pattern": "delete_.*", "behavior": "deny", "reason": "Destructive actions forbidden"}]}')

# Initialize the engine
engine = subiectus_core.GovernanceEngine("policies/policy.json")

# Test the check function
result = engine.check("delete_user", {})
print(f"Decision: {result.decision}")
print(f"Reason: {result.reason}")