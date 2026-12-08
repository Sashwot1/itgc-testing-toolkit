# AI Review Log

All AI output in this project is a draft. Every finding was reviewed against
the exception evidence before being accepted. This log records what the AI
got wrong and what was changed.

Model: llama3.2:3b, run locally with Ollama (temperature 0)

| Control | Issue found in AI draft | Type | Correction made |
|---|---|---|---|
| AC-01 | Stated all 3 exception accounts were "active"; E1007 was disabled, but 6 days late | Factual error | Separated active accounts (E1004, E1005) from late disablement (E1007) |
| AC-01 | Did not mention E1004 login on 2026-11-20, 36 days after termination | Missed key risk | Added post-termination login to Condition and Effect |
| AC-01 | Generic Effect and Recommendation | Weak content | Added specific actions: disable accounts, investigate login |
| AC-03 | Did not note E1006 is an IT account (higher risk) | Missed key risk | Added risk context for IT account |
| AC-03 | Generic "industry best practices" wording | Weak content | Replaced with specific action: enforce MFA for E1006 and E1009 |
| CM-01 | Grouped 3 different exception types as one | Lost detail | Split into: no ticket (DEP2007), never approved (DEP2004), approved after deployment (DEP2002) |
| CM-01 | Did not note DEP2004 and DEP2007 affected the General Ledger | Missed key risk | Added financial system impact |
| CM-02 | Stated approver = requester AND developer for both tickets; true only for CHG1006 | Factual error | Corrected: CHG1003 developer self-approved; CHG1006 requester, developer and approver were the same person |
| CM-02 | Recommended training only | Weak content | Recommended system-enforced approval separation and review of both changes |
| OP-01 | Did not note BKP3004 is the General Ledger | Missed key risk | Prioritized BKP3004 |
| OP-01 | Recommendation was not an action | Weak content | Added: confirm later successful backup; auto-create tickets on failure |