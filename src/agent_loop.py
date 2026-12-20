"""Toy agent loop: observe -> think (rule) -> act (tool) -> observe.
Week 1 exercise: replace rule_think with an LLM call, keep guardrails.
"""
from dataclasses import dataclass, field

MUST_NOT_MISS = {"chest pain": "ACS / PE — escalate, ECG + troponin",
                 "sudden weakness": "stroke — FAST, urgent imaging",
                 "severe breathlessness": "respiratory failure / PE — SpO2, escalate"}

@dataclass
class Trace:
    steps: list = field(default_factory=list)
    def log(self, s): self.steps.append(s)

def tool_must_not_miss(symptom: str) -> str | None:
    for k, v in MUST_NOT_MISS.items():
        if k in symptom.lower():
            return v
    return None

def run(symptom: str, max_steps: int = 3) -> dict:
    trace = Trace()
    trace.log(f"observe: {symptom}")
    for i in range(max_steps):
        alert = tool_must_not_miss(symptom)          # act: tool call
        trace.log(f"step{i} tool=must_not_miss -> {alert}")
        if alert:
            return {"action": "escalate", "alert": alert, "trace": trace.steps,
                    "abstain": False, "clinician_decides": True}
        return {"action": "ask_next_question", "alert": None, "trace": trace.steps,
                "abstain": True, "clinician_decides": True,
                "next_question": "Onset, severity, associated symptoms, red flags?"}
    return {"action": "abstain", "trace": trace.steps, "abstain": True, "clinician_decides": True}

if __name__ == "__main__":
    for s in ["chest pain since morning", "mild cough 3 days"]:
        print(s, "=>", run(s))
