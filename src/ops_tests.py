import pandas as pd

backups = pd.read_csv("data/backup_jobs.csv", parse_dates=["run_date"])
incidents = pd.read_csv("data/incident_tickets.csv", parse_dates=["opened_date"])

#OP-01: every failed backup has a follow-up incident ticket

failed = backups[backups["status"] == "Failed"]

# Match each failed backup to a ticket (the columns have different names in each file)

merged = failed.merge(incidents, left_on="job_id", right_on="related_job_id", how="left", suffixes=("_backup", "_ticket"))

# Exception: no ticket was found

op01_exceptions = merged[merged["ticket_id"].isna()]


print("OP-01: Failed backups have a follow-up ticket")
print(f"Total backup jobs: {len(backups)}")
print(f"Failed backups tested: {len(failed)}")
print(f"Exceptions found: {len(op01_exceptions)}")
print()
print(op01_exceptions[["job_id", "system", "run_date", "status_backup"]])

op01_exceptions.to_csv("output/OP-01_exceptions.csv", index=False)

