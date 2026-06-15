# Save this as examples/basic_usage.py
from subiectus import GovernanceEngine

# 1. Setup the Engine
# In a real project, this would be your central gatekeeper
engine = GovernanceEngine("policies/policy.json")

def process_agent_request(action, target):
    print(f"--- Processing: {action} on {target} ---")
    
    # 2. Check against policy
    result = engine.check(action, {"target": target})
    
    # 3. Handle the response
    if result.decision == 0: # ALLOWED
        print("Result: Action passed governance. Executing...")
    elif result.decision == 1: # DENIED
        print(f"Result: Action BLOCKED. Reason: {result.reason}")
    elif result.decision == 2: # REQUIRE_APPROVAL
        print(f"Result: ACTION PENDING. Reason: {result.reason}")
        # Here you would call your UI/WebHook logic

# Simulation
process_agent_request("get_status", "production_server")
process_agent_request("delete_database", "client_data")