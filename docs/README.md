# Subiectus 🛡️

**The Governance & Human-in-the-Loop Layer for AI Agents.**

Subiectus is a lightweight, framework-agnostic safety layer that acts as a "Circuit Breaker" for your autonomous agents. Instead of giving your agents unchecked execution authority, Subiectus forces high-stakes actions to undergo human verification before committing to the environment.

### Why Subiectus?
Modern agent frameworks (like LangGraph) are incredible at reasoning, but they lack a native, standardized way to handle "Permission-to-Act." Subiectus solves this by:

* **Action Interception:** Automatically intercepts tool calls before they hit your database or API.
* **Policy Enforcement:** Defines which actions are "Safe" (auto-approve) and which are "High-Stakes" (require approval).
* **Human-in-the-Loop (HITL):** Seamlessly pauses agent threads until a user provides a signal via CLI or Web Dashboard.
* **Audit Logging:** Every decision is captured for compliance and retrospective analysis.

### Quick Start

```python
from sujetar import Subiectus

# Initialize the gatekeeper
gate = Subiectus(policy="strict")

# Wrap your sensitive tool calls
@gate.protect(action="database_delete")
def execute_query(query):
    # This will not run until the human approves via Subiectus
    db.run(query)