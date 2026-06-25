import pandas as pd

print("CyberShield Analytics")

logs = pd.read_csv("security_logs.csv")

print("\nSecurity Logs")
print(logs)

failed_logins = logs[logs["Status"] == "Failed"]

print("\nFailed Login Attempts")
print(failed_logins)

threats = failed_logins.groupby("IP_Address").size()

print("\nThreat Analysis")

for ip, count in threats.items():

    if count >= 5:
        print(f"ALERT: High Risk Threat from {ip}")

    elif count >= 3:
        print(f"WARNING: Medium Risk Threat from {ip}")

    else:
        print(f"INFO: Low Risk Activity from {ip}")