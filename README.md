# Clinical Copilot Lab — Zipan Lyu

Doctor-facing medical agentic AI: reproducible research + industry-grade engineering.
GitHub: https://github.com/lyuzipan

## Goal
Build and evaluate a clinical copilot for low-resource outpatient clinics:
cross-department differentials, must-not-miss conditions, next discriminating questions.
Decision support only — clinician decides. No patient data in this repo. No efficacy claim.

## Roadmap (6 weeks)
1. how-agentic Part 1 (Agent Loop, Harness/MCP/Skill, Context, RAG/Memory) — toy triage agent
2. MedAgentGym reproduction — 1 biomedical task in Docker, trajectory + cost logged
3. Clinical evaluation — leakage-aware split, pool coverage, top-5, must-not-miss recall, abstention, calibration, error analysis + ablation
4. Portfolio — public repo, README, demo, evaluation report, limitations

## Engineering standard
Docker, tests, CI, logging/tracing, cost/latency budget, safety guardrails, human-in-the-loop, audit trail.

## Week 1 start
Run: `python3 src/agent_loop.py` then `python3 -m pytest tests/ -q` (or unittest).
