# Week 1 Ch2 — Harness / MCP / Skill (clinical mapping)
Model = brain (LLM). Harness = body+rules: loop, tools, memory, guardrails, logging, eval.
Same model, better harness -> safer, reproducible, auditable.
MCP = standard plug for tools/data (guideline search, calculator, EHR read-only) — like USB-C for agents.
Skill = reusable playbook (e.g. chest-pain workup skill: must-not-miss -> discriminating Qs -> escalate criteria).
Clinical harness musts: max_steps, abstention, audit trace, human-in-loop, privacy (no patient data to external tools), cost/latency budget.
Quiz: guideline lookup = MCP tool; chest-pain pathway = Skill; trace+guardrails = Harness.
