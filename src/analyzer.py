from collections import defaultdict
from datetime import datetime

LOG_FILE = "logs/auth.log"
ALERT_FILE = "reports/alerts.log"
THRESHOLD = 3

failed_attempts = defaultdict(list)
successful_logins = defaultdict(list)
alerts = []

with open(LOG_FILE, "r") as file:
    for line in file:
        parts = line.split()

        timestamp = datetime.strptime(
            parts[0] + " " + parts[1],
            "%Y-%m-%d %H:%M:%S"
        )

        event = parts[2]
        user = parts[3].split("=")[1]
        ip = parts[4].split("=")[1]

        key = (user, ip)

        if event == "LOGIN_FAILED":
            failed_attempts[key].append(timestamp)

        elif event == "LOGIN_SUCCESS":
            successful_logins[key].append(timestamp)

for key, attempts in failed_attempts.items():

    user, ip = key

    if len(attempts) >= THRESHOLD:

        last_failure = max(attempts)

        success_after = any(
            login > last_failure
            for login in successful_logins[key]
        )

        severity = "HIGH" if success_after else "MEDIUM"

        alert = (
            f"[ALERT] Suspicious Login Activity\n"
            f"User: {user}\n"
            f"Source IP: {ip}\n"
            f"Failed Attempts: {len(attempts)}\n"
            f"Severity: {severity}\n"
            f"Successful Login After Failures: {success_after}\n"
            f"{'-' * 40}"
        )

        alerts.append(alert)

print("=== SOC SECURITY ANALYSIS ===")

if alerts:
    for alert in alerts:
        print("\n" + alert)
else:
    print("No suspicious activity detected.")

with open(ALERT_FILE, "w") as file:
    if alerts:
        file.write("\n".join(alerts) + "\n")
    else:
        file.write("No suspicious activity detected.\n")

print(f"\nAlerts saved to: {ALERT_FILE}")
