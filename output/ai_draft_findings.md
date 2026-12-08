# AI DRAFT FINDINGS - NOT YET REVIEWED
Model: llama3.2:3b (run locally with Ollama)

## AC-01: Terminated users removed within 1 day
Draft Audit Finding:

**Condition:** 3 of 4 terminated user accounts were not disabled within 1 day of the employee's termination date. Specifically, E1004, E1005, and E1007 were found to have active accounts despite being terminated on 2026-10-15, 2026-11-02, and 2026-11-06, respectively.

**Criteria:** User accounts must be disabled within 1 day of the employee's termination date.

**Cause:** To be confirmed with management.

**Effect:** The failure to remove terminated user accounts in a timely manner poses a risk to the organization, as it may allow unauthorized access to sensitive data and systems. This could lead to security breaches and reputational damage.

**Recommendation:** The IT department should review and update their processes to ensure that all terminated user accounts are disabled within 1 day of the termination date. Additionally, the IT department should provide a plan to rectify the existing exceptions and implement a more robust monitoring process to prevent similar issues in the future.

## AC-03: Active users have MFA enabled
Audit Finding:

**Condition**: 2 of 10 active user accounts (E1006 and E1009) do not have multi-factor authentication (MFA) enabled.

**Criteria**: All active user accounts must have multi-factor authentication enabled.

**Cause**: To be confirmed with management.

**Effect**: The lack of MFA on these accounts may increase the risk of unauthorized access to sensitive data and systems, potentially compromising the organization's security posture.

**Recommendation**: The IT department should confirm with management the reason for the exceptions and implement MFA for the affected accounts as soon as possible. Additionally, the IT department should review and update the organization's MFA policy to ensure it is aligned with industry best practices and regulatory requirements.

## CM-01: Deployments approved before go-live
Audit Finding: CM-01 - Deployments approved before go-live

Condition: 3 of 8 production deployments (DEP2002, DEP2004, DEP2007) did not have a change ticket approved on or before the deployment date.

Criteria: Every production deployment must have a change ticket approved on or before the deployment date.

Cause: To be confirmed with management.

Effect: The lack of approved change tickets for these deployments poses a risk to the organization, as it may indicate inadequate change management processes, potentially leading to unauthorized changes or disruptions to critical systems.

Recommendation: The IT department should review and document the change management process to ensure that all production deployments have a change ticket approved prior to deployment. Additionally, the IT department should investigate the reasons for the exceptions found and implement corrective actions to prevent similar instances in the future.

## CM-02: No self-approved changes
Audit Finding: CM-02 - No self-approved changes

Condition: Out of 7 tested, 2 instances (CHG1003 and CHG1006) were found where the approver was the same as the requester and developer.

Criteria: The approver of a change must be different from the requester and the developer.

Cause: To be confirmed with management.

Effect: The lack of separation of duties increases the risk of unauthorized changes being made, potentially compromising the integrity of the system and the organization's data.

Recommendation: Implement a review process to ensure that the approver, requester, and developer are different for all changes, and provide training to users on the importance of proper change control procedures.

## OP-01: Failed backups have follow-up
Audit Finding:

**Condition**: 2 of 4 failed backup jobs (BKP3004 and BKP3009) did not have an incident ticket for follow-up.

**Criteria**: Every failed backup job must have an incident ticket for follow-up.

**Cause**: To be confirmed with management.

**Effect**: The lack of follow-up for failed backup jobs poses a risk to the organization's data integrity and availability, potentially leading to data loss or corruption.

**Recommendation**: The IT auditor recommends that management review and confirm the cause of the exception and implement a plan to ensure that all failed backup jobs have an incident ticket for follow-up.
