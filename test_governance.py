import subiectus_core
import json

def test():
    engine = subiectus_core.GovernanceEngine("policies/policy.json")
    
    # Test 1: Allowed Action
    res1 = engine.check("get_status", {"target": "server"})
    print(f"Test 1 (get_status): {res1.decision} - {res1.reason}")
    
    # Test 2: Denied Action
    res2 = engine.check("delete_database", {"target": "prod_db"})
    print(f"Test 2 (delete_database): {res2.decision} - {res2.reason}")

test()