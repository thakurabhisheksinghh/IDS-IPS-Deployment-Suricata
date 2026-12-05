# IDS/IPS Deployment Using Suricata

## Project Overview
This project demonstrates the deployment and configuration of Suricata as an Intrusion Detection and Prevention System (IDS/IPS) in a virtual lab environment.

The project includes custom detection rules, network traffic monitoring, alert analysis using Python, CSV report generation, and a SOC monitoring dashboard.

## Objectives
- Configure Suricata for network traffic monitoring.
- Create custom ICMP detection and IPS rules.
- Monitor and analyze network security events.
- Generate CSV reports from Suricata EVE JSON logs.
- Visualize alert information using a Streamlit dashboard.

## Lab Environment
- Host OS: Windows 11
- Virtualization: VMware Workstation Pro 17
- Sensor: Ubuntu Linux
- Traffic Generator: Kali Linux
- IDS/IPS Engine: Suricata 8.0.3
- Programming Language: Python
- Dashboard: Streamlit

## Project Structure
```text
IDS-IPS-Deployment-Suricata/
├── config/
│   ├── suricata.yaml
│   └── local.rules
├── documentation/
├── reports/
│   └── suricata_alerts.csv
├── screenshots/
├── scripts/
│   ├── alrt_analyser.py
│   └── soc_dashboard.py
├── README.md
└── requirements.txt
```

## Custom Detection Rules
The project includes custom ICMP rules:
- Alert rule: Detects ICMP Echo Requests.
- Drop rule: Configured to block ICMP Echo Requests when Suricata is operating in supported inline IPS mode.

## Python Alert Analysis
The Python analyzer processes Suricata EVE JSON alert logs, summarizes detected events, and exports alert information to CSV.

## SOC Monitoring Dashboard
A Streamlit dashboard displays alert statistics, alert signatures, and source IP information using the generated CSV report.

## Important Note
The project uses a controlled virtual lab for testing. Detection and blocking results should be interpreted according to the tests documented in the project report. A configured IPS rule alone does not establish successful packet blocking.

## Author
Abhishek Singh

## License
This project is intended for educational and authorized cybersecurity lab use.