# Subiectus 🛡️

<img src="docs/subiectus_logo.png" alt="Subiectus Logo" width="600px">

**The C++ Backed Governance & Human-in-the-Loop Layer for AI Agents.**

Subiectus is a high-performance, framework-agnostic safety layer that acts as a "Circuit Breaker" for your autonomous agents. By utilizing a high-speed C++ core, it provides real-time policy enforcement with minimal latency, forcing high-stakes actions to undergo human verification before committing to the environment.

### Why Subiectus?
Modern agent frameworks are incredible at reasoning, but they often lack a native, standardized way to handle "Permission-to-Act." Subiectus solves this by:

* **High-Performance C++ Core:** The `subiectus_core` engine ensures minimal overhead, making it suitable for high-throughput autonomous systems.
* **Action Interception:** Automatically intercepts tool calls before they hit your database or API.
* **Policy Enforcement:** Defines which actions are "Safe" (auto-approve) and which are "High-Stakes" (require approval).
* **Human-in-the-Loop (HITL):** Seamlessly pauses agent threads until a user provides a signal via CLI or Web Dashboard.
* **Audit Logging:** Every decision is captured for compliance and retrospective analysis.

### Quick Start

```python
from subiectus import GovernanceEngine

# Initialize the gatekeeper (powered by our C++ core)
engine = GovernanceEngine(policy="policies/policy.json")

# Wrap your sensitive tool calls
@engine.protect(action="database_delete")
def execute_query(query):
    # This will not run until the human approves via the GovernanceEngine
    db.run(query)


For questions, feature requests, or bug reports, please open a GitHub Issue.

For private inquiries, you can reach the maintainer at jielabs.dev@gmail.com.

Built with passion at JieLabs.