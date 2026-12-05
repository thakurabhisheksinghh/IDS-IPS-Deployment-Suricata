import json
import csv
import os
from collections import Counter

LOG_FILE = "/var/log/suricata/eve.json"
CSV_FILE = os.path.expanduser("~/suricata_alerts.csv")

alerts = []

with open(LOG_FILE, "r") as file:
    for line in file:
        try:
            event = json.loads(line)

            if event.get("event_type") == "alert":
                alerts.append(event)

        except json.JSONDecodeError:
            continue

print("\n===== SURICATA ALERT ANALYSIS =====")
print(f"Total alerts detected: {len(alerts)}")

if alerts:
    signatures = Counter(
        alert.get("alert", {}).get("signature", "Unknown")
        for alert in alerts
    )

    print("\nAlert Summary:")
    for signature, count in signatures.items():
        print(f"{signature}: {count}")

    with open(CSV_FILE, "w", newline="") as csvfile:
        fields = [
            "timestamp", "source_ip", "destination_ip",
            "protocol", "signature", "severity", "sid"
        ]

        writer = csv.DictWriter(csvfile, fieldnames=fields)
        writer.writeheader()

        for alert in alerts:
            details = alert.get("alert", {})

            writer.writerow({
                "timestamp": alert.get("timestamp", ""),
                "source_ip": alert.get("src_ip", ""),
                "destination_ip": alert.get("dest_ip", ""),
                "protocol": alert.get("proto", ""),
                "signature": details.get("signature", ""),
                "severity": details.get("severity", ""),
                "sid": details.get("signature_id", "")
            })

    print(f"\nCSV report saved to: {CSV_FILE}")

else:
    print("No alerts found.")

