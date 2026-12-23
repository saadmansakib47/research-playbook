# Threat Model Template

> Complete in **Phase 1/2** for security, adversarial ML, vehicular/CPS, or safety-critical projects. Keep it explicit and realistic — align all evaluations with the stated attacker capabilities.

- **System / Asset Protected:** `<what is being defended>`
- **Security / Safety Properties:** `<Confidentiality / Integrity / Availability / Safety invariant>`
- **Trust Boundaries:** `<what is trusted vs. untrusted (e.g., ECU, broker, network, cloud)>`

## 1. Adversary Profile

- **Attacker Goal(s):** `<e.g., evade detection, inject malicious update, degrade availability, compromise safety>`
- **Knowledge:** `[ ]` White-box · `[ ]` Gray-box · `[ ]` Black-box — details: `<what the attacker knows>`
- **Capabilities & Access:** `<e.g., compromise network channel, modify inputs within bounds, access public API>`
- **Constraints (realism checks):** `<functionality preservation, rate limits, physical limits, compute/budget>`
- **Out-of-Scope Threats:** `<explicitly state what is NOT covered (e.g., physical key extraction, insider root)>`

## 2. Attack Surface & Scenarios

| Scenario ID | Attack Vector | Target Component | Adaptive to Defense? | Evaluation Split / Method |
| :--- | :--- | :--- | :--- | :--- |
| T1 | `<vector>` | `<component>` | `Yes / No` | `<testbed / temporal split>` |
| T2 | `<vector>` | `<component>` | `Yes / No` | `<testbed / temporal split>` |

## 3. Residual Risks & Disclosure

- **Known residual risks / bypasses:** `<honest summary>`
- **Responsible disclosure plan (if real vulnerabilities exist):** `<vendor contact, timeline, embargo>`
