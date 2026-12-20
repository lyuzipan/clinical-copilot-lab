# Week 1 Ch1 — Agent Loop (clinical mapping)
Loop: Observe -> Think/Plan -> Act (tool) -> Observe result -> repeat / stop
- Observe: chief complaint, vitals, history (structured, not raw dump)
- Think: differential + must-not-miss first
- Act: tool call (guideline search, risk calculator, ask discriminating question)
- Stop: escalate / abstain / clinician decides — never autonomous diagnosis
Failure modes: infinite loop (max_steps), tool hallucination, premature closure, no abstention
Exercise: add 5 must-not-miss rules + tests; write where rule agent fails vs LLM agent

Quiz 2026-12-20: epigastric pain 2h -> B correct. Must-not-miss: ACS (epigastric pain can be MI), perforated ulcer, pancreatitis, AAA. Discriminating Qs: exertional? radiation to jaw/arm? sweating/nausea? pain character, vitals, ECG if indicated.
