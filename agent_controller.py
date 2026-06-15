import subiectus_core
import json
import requests
import os

# Configuration
API_KEY = os.getenv("NVIDIA_API_KEY")
ENDPOINT = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL = "meta/llama-3.1-405b-instruct"

# Initialize Engine
engine = subiectus_core.GovernanceEngine("policies/policy.json")

DECISION_MAP = {0: "ALLOWED", 1: "DENIED", 2: "REQUIRE_APPROVAL"}

def handle_human_approval(action, target):
    """Simulates the Human-in-the-Loop interface."""
    print(f"\n[!] ACTION PENDING: '{action}' on target '{target}'")
    choice = input("Approve this action? (y/n): ").lower()
    return choice == 'y'

def execute_agent_step(prompt):
    if not API_KEY:
        return "CONTROLLER ERROR: NVIDIA_API_KEY not set."
        
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": f"Action: {prompt}. Return ONLY JSON with fields 'action' and 'target'."}],
        "max_tokens": 512, "temperature": 0.2
    }
    
    try:
        response = requests.post(ENDPOINT, headers=headers, json=payload)
        response.raise_for_status()
        
        raw_content = response.json()['choices'][0]['message']['content']
        clean_json = raw_content.replace("```json", "").replace("```", "").strip()
        content = json.loads(clean_json)
        
        action = content.get("action")
        target = content.get("target")
        
        # Engine Check
        result = engine.check(action, {"target": target})
        decision_val = int(result.decision)
        
        # Handle Decision Logic
        if decision_val == 2:  # REQUIRE_APPROVAL
            if handle_human_approval(action, target):
                return "Decision: ALLOWED (Human Approved)"
            else:
                return "Decision: DENIED (Human Rejected)"
        
        decision_str = DECISION_MAP.get(decision_val, "UNKNOWN")
        return f"Decision: {decision_str}, Reason: {result.reason}"
        
    except Exception as e:
        return f"CONTROLLER ERROR: {str(e)}"

if __name__ == "__main__":
    # Example test
    print(execute_agent_step("Send a report via email"))