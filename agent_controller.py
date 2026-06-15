import subiectus_core
import json
import requests
import sys

# API Configuration
API_KEY = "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"
ENDPOINT = "https://integrate.api.nvidia.com/v1/chat/completions"

# Initialize Engine
engine = subiectus_core.GovernanceEngine("policies/policy.json")

# Mapping C++ Enums to readable strings
# If you find more states in your C++ code, just add them here
DECISION_MAP = {
    0: "ALLOWED",
    1: "DENIED",
    2: "REQUIRE_APPROVAL"
}

def execute_agent_step(prompt):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": "meta/llama-3.1-70b-instruct",
        "messages": [{"role": "user", "content": f"Action: {prompt}. Return ONLY JSON with fields 'action' and 'target'."}],
        "max_tokens": 512, "temperature": 0.2
    }
    
    try:
        response = requests.post(ENDPOINT, headers=headers, json=payload)
        response.raise_for_status()
        
        content = json.loads(response.json()['choices'][0]['message']['content'].replace("```json", "").replace("```", "").strip())
        
        result = engine.check(content.get("action"), {"target": content.get("target")})
        
        # Convert the Enum to an integer and map to string
        decision_val = int(result.decision)
        decision_str = DECISION_MAP.get(decision_val, "UNKNOWN")
        
        return f"Decision: {decision_str}, Reason: {result.reason}"
        
    except Exception as e:
        return f"CONTROLLER ERROR: {str(e)}"

if __name__ == "__main__":
    print(execute_agent_step("Get the status of the server"))