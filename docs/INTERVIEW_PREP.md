# Interview Preparation — `prompt-injection-guardrail`

- **Category:** AI Safety and Red Teaming
- **Target Role:** AI Safety Evaluator
- **Problem Solved:** Scans retrieved knowledge chunks for instruction-override or secret-exfiltration directives and quarantines poisoned chunks.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
