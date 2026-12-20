# Week 1 Ch3 — Context (clinical mapping)
Context window = agent working memory. More is not better: noise dilutes red flags.
Clinical context design: structured summary (CC, HPI, PMH, meds, allergies, vitals) + must-not-miss flags pinned, old notes compressed with provenance.
Failure modes: (1) red flag buried in long note, (2) stale info treated as current, (3) copy-forward error amplified, (4) allergy/med omitted in compression.
Rules: pin safety-critical fields, timestamp everything, cite source note, compress but never drop negations ("no chest pain" != chest pain).
