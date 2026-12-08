import pandas as pd

# loading the two exports
hr = pd.read_csv("data/hr_terminations.csv", parse_dates=["termination_date"])
users = pd.read_csv("data/user_accounts.csv", parse_dates=["last_login", "disabled_date"])

# match each terminated employee to their account using employee ID
merged = hr.merge(users, on="employee_id", how="left", suffixes=("_hr", "_it"))

# finding out after how many days the account was disabled after termination
merged["days_to_disable"] = (merged["disabled_date"] - merged["termination_date"]).dt.days

# applying the rule of disabling accounts within 1 day of termination
still_active = merged["status"] == "Active"
disabled_late = (merged["status"] == "Disabled") & (merged["days_to_disable"] > 1)

merged["reason"] = ""
merged.loc[still_active, "reason"] = "Account still active after termination"
merged.loc[disabled_late, "reason"] = "Account disabled late"

# 5. Extra risk check: was the account used after the person left?
merged["login_after_termination"] = merged["last_login"] > merged["termination_date"]

# 6. Keep only the exceptions and show them
exceptions = merged[still_active | disabled_late]

print("AC-01: Terminated users removed within 1 day")
print(f"Terminated employees tested: {len(merged)}")
print(f"Exceptions found: {len(exceptions)}")
print()
print(exceptions[["employee_id", "name_hr", "termination_date", "status",
                  "days_to_disable", "last_login", "login_after_termination", "reason"]])

# ----------------------------------------------------------
# AC-03: Active users must have MFA enabled
# ----------------------------------------------------------

active_users = users[users["status"] == "Active"]
no_mfa = active_users[active_users["mfa_enabled"] == "No"]

print()
print("AC-03: Active users must have MFA enabled")
print(f"Active accounts tested: {len(active_users)}")
print(f"Exceptions found: {len(no_mfa)}")
print()
print(no_mfa[["employee_id", "username", "name", "department", "role", "mfa_enabled"]])


exceptions.to_csv("output/AC-01_exceptions.csv", index=False)
no_mfa.to_csv("output/AC-03_exceptions.csv", index=False)

