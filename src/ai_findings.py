import ollama
import pandas as pd
from pathlib import Path

MODEL = "llama3.2:3b"
# Each control: its name, the rule, and how many items were tested (from the test output)
controls = {
    "AC-01": {"name": "Terminated users removed within 1 day",
              "criteria": "User accounts must be disabled within 1 day of the employee's termination date.",
              "tested": 4},
    "AC-03": {"name": "Active users have MFA enabled",
              "criteria": "All active user accounts must have multi-factor authentication enabled.",
              "tested": 10},
    "CM-01": {"name": "Deployments approved before go-live",
              "criteria": "Every production deployment must have a change ticket approved on or before the deployment date.",
              "tested": 8},
    "CM-02": {"name": "No self-approved changes",
              "criteria": "The approver of a change must be different from the requester and the developer.",
              "tested": 7},
    "OP-01": {"name": "Failed backups have follow-up",
              "criteria": "Every failed backup job must have an incident ticket for follow-up.",
              "tested": 4},
}

template = Path("prompts/finding_prompt.txt").read_text()

report = ["# AI DRAFT FINDINGS - NOT YET REVIEWED", f"Model: {MODEL} (run locally with Ollama)", ""]

for control_id, info in controls.items():
    exceptions = pd.read_csv(f"output/{control_id}_exceptions.csv")

    prompt = template.format(
        control_id=control_id,
        control_name=info["name"],
        criteria=info["criteria"],
        tested=info["tested"],
        exception_count=len(exceptions),
        exceptions=exceptions.to_csv(index=False),
    )

    print(f"Drafting finding for {control_id}...")
    response = ollama.generate(model=MODEL, prompt=prompt, options={"temperature": 0})

    report.append(f"## {control_id}: {info['name']}")
    report.append(response["response"])
    report.append("")

Path("output/ai_draft_findings.md").write_text("\n".join(report), encoding="utf-8")
print("\nDrafts saved to output/ai_draft_findings.md - review before use.")