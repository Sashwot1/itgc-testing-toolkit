# AI-Assisted ITGC Testing Toolkit

A small toolkit that tests IT General Controls (ITGCs) across access, change management
and IT operations, using Python for the tests and a locally run AI model to draft audit
findings. All AI output is reviewed by a human before it is accepted.

**All data is synthetic.** Fictional names; no real company or personal data.

## Why I built this
To learn how ITGC controls testing works in practice: defining the population, testing
it against a control, documenting exceptions as evidence, and writing findings.

## Controls tested

| ID | Domain | Control | Test | Tested | Exceptions |
|---|---|---|---|---|---|
| AC-01 | Access | Terminated users removed within 1 day | Match HR terminations to accounts by employee ID; flag active or late-disabled accounts and post-termination logins | 4 | 3 |
| AC-03 | Access | Active users have MFA | Flag active accounts without MFA | 10 | 2 |
| CM-01 | Change management | Deployments approved before go-live | Start from the deployment log; flag deployments with no ticket, no approval, or approval after deployment | 8 | 3 |
| CM-02 | Change management | No self-approved changes (segregation of duties) | Flag tickets where the approver is the requester or developer | 7 | 2 |
| OP-01 | IT operations | Failed backups have follow-up | Flag failed backup jobs with no incident ticket | 4 | 2 |

Known exceptions were planted in the synthetic data, and every test found exactly the
expected ones. This confirms the tests work as intended.

## How it works
1. **Test:** Python (pandas) scripts re-perform each control against the full population.
2. **Evidence:** exceptions are exported to CSV, and a SHA-256 manifest records a hash
   of each file with a UTC timestamp. `verify_evidence.py` detects any later changes.
3. **AI draft:** `ai_findings.py` sends the exceptions to a local model (llama3.2:3b via
   Ollama, temperature 0) to draft findings in Condition / Criteria / Cause / Effect /
   Recommendation format. The model is told not to guess the cause.
4. **Human review:** every draft was checked against the evidence. Corrections are logged
   in `ai_review_log.md`, and the final versions are in `output/reviewed_findings.md`.

**Why a local model?** Audit data is confidential. Running the model locally means
the data never leaves the machine.

## What the AI review showed
The model restated counts and IDs accurately, but made one factual error, merged different
exception types, missed which systems were financially significant, and gave generic
recommendations. Human review remains essential.

## Project structure
```
data/        synthetic exports (HR, user accounts, change tickets, deployments, backups, incidents)
src/         test scripts, evidence hashing and verification, AI drafting
prompts/     the exact prompt sent to the model
output/      exception evidence, manifest, AI drafts, reviewed findings
ai_review_log.md   record of every AI correction
```

## How to run
```
python -m pip install pandas ollama
python src/access_tests.py
python src/change_tests.py
python src/ops_tests.py
python src/evidence.py
python src/verify_evidence.py
python src/ai_findings.py      # requires Ollama with llama3.2:3b
```

## Limitations
- Small synthetic datasets; a real audit would also validate that each export is complete
  and accurate before testing it.
- Covers one system per control; real environments have many systems in scope.
- Program development (SDLC) controls are out of scope.

