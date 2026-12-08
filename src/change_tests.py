import pandas as pd

tickets = pd.read_csv("data/change_tickets.csv", parse_dates=["approval_date"])
deployments = pd.read_csv("data/deployments.csv", parse_dates=["deployment_date"])

merged = deployments.merge(tickets, on ="ticket_id", how="left", suffixes=("_deploy", "_ticket"))


no_ticket = merged["ticket_id"].isna()
no_approval = merged["ticket_id"].notna() & merged["approval_date"].isna()
approved_after = merged["approval_date"] > merged["deployment_date"]

merged["reason"] = ""
merged.loc[no_ticket, "reason"] = "Deployed with no change ticket"
merged.loc[no_approval, "reason"] = "Ticket was never approved"
merged.loc[approved_after, "reason"] = "Approved after deployment"

cm01_exceptions = merged[no_ticket | no_approval | approved_after]

print("CM-01: Deployments approved before go-live")
print(f"Deployments tested: {len(merged)}")
print(f"Exceptions found: {len(cm01_exceptions)}")
print()
print(cm01_exceptions[["deployment_id", "system_deploy", "ticket_id", "deployed_by",
                       "deployment_date", "approved_by", "approval_date", "reason"]])

# CM-02: Segregation of duties - nobody approves their own change

self_approved = (tickets["approved_by"] == tickets["developer"]) | \
                (tickets["approved_by"] == tickets["requested_by"])

cm02_exceptions = tickets[self_approved]

print()
print("CM-02: No self-approved changes (segregation of duties)")
print(f"Tickets tested: {len(tickets)}")
print(f"Exceptions found: {len(cm02_exceptions)}")
print()
print(cm02_exceptions[["ticket_id", "system", "requested_by", "developer", "approved_by"]])

cm01_exceptions.to_csv("output/CM-01_exceptions.csv", index=False)
cm02_exceptions.to_csv("output/CM-02_exceptions.csv", index=False)

