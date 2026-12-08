# Reviewed Audit Findings

AI drafts (output/ai_draft_findings.md) were reviewed against the exception
evidence and corrected. See ai_review_log.md for every change made.
All data is synthetic.

## AC-01: Terminated users removed within 1 day
**Condition:** 3 of 4 terminated employees did not have their accounts disabled within 1 day. E1004 and E1005 were still active at the time of testing. E1007 was disabled 6 days after termination. E1004 recorded a login on 2026-11-20, 36 days after termination.
**Criteria:** User accounts must be disabled within 1 day of the employee's termination date.
**Cause:** To be confirmed with management.
**Effect:** Former employees' accounts could be used to access systems without authorization. The login on E1004 suggests this may already have happened.
**Recommendation:** Disable E1004 and E1005 immediately and investigate the E1004 login. Link HR terminations to account removal and reconcile HR and system records regularly.

## AC-03: Active users have MFA enabled
**Condition:** 2 of 10 active accounts (E1006, E1009) do not have MFA enabled. E1006 is an IT account.
**Criteria:** All active user accounts must have multi-factor authentication enabled.
**Cause:** To be confirmed with management.
**Effect:** Without MFA, a stolen password is enough to log in. The risk is higher for E1006 because IT accounts usually have wider access.
**Recommendation:** Enable MFA for E1006 and E1009, and enforce MFA through system policy so it cannot be turned off for individual users.

## CM-01: Deployments approved before go-live
**Condition:** 3 of 8 deployments did not meet the control. DEP2007 was deployed with no change ticket. DEP2004 had a ticket that was never approved. DEP2002 was approved one day after it went live. DEP2004 and DEP2007 affected the General Ledger.
**Criteria:** Every production deployment must have a change ticket approved on or before the deployment date.
**Cause:** To be confirmed with management.
**Effect:** Unapproved changes to the General Ledger could affect financial data without anyone reviewing them. DEP2007 shows changes can reach production outside the ticket process.
**Recommendation:** Review DEP2007 and DEP2004 to confirm what changed. Require an approved ticket before deployment is technically allowed.

## CM-02: No self-approved changes
**Condition:** 2 of 7 changes were self-approved. For CHG1003, the developer (kpatel) approved their own change. For CHG1006, one person (achen) requested, developed and approved the change, which modified the General Ledger journal entry limit. Both users have admin access.
**Criteria:** The approver of a change must be different from the requester and the developer.
**Cause:** To be confirmed with management.
**Effect:** Without segregation of duties, one person can make and approve an unauthorized change. CHG1006 directly affects financial controls.
**Recommendation:** Configure the ticket system to block self-approval. Have an independent reviewer check CHG1003 and CHG1006.

## OP-01: Failed backups have follow-up
**Condition:** 2 of 4 failed backups (BKP3004, BKP3009) had no incident ticket. BKP3004 was the General Ledger backup.
**Criteria:** Every failed backup job must have an incident ticket for follow-up.
**Cause:** To be confirmed with management.
**Effect:** If failures go unnoticed, recent data may not be recoverable. This matters most for the General Ledger.
**Recommendation:** Confirm that successful backups ran after these failures. Set up automatic tickets when a backup fails.