# Week 1 Ch4 — RAG / Memory (clinical mapping)
RAG: retrieve relevant guideline chunks -> ground answer -> cite source+version/date. Prevents hallucinated thresholds.
Memory: long-term (patient longitudinal summary, clinician preferences) vs short-term context. Write carefully: wrong memory poisons future visits.
Clinical rules: cite guideline version, retrieval must show provenance, no patient data in public vector store, memory correction/deletion path, stale guideline = safety risk.
Evaluation: retrieval recall (did we fetch right chunk?) separate from answer accuracy; leakage-aware splits.
Part 1 done: Loop + Harness/MCP/Skill + Context + RAG/Memory. Next: MedAgentGym reproduction.
