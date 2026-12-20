Local SOC Log Analyzer

Project Overview

A beginner-friendly cybersecurity project that simulates basic SOC Level 1 monitoring and security event analysis using Python.

The project analyzes authentication logs, detects repeated failed login attempts, classifies suspicious activity, and generates security alerts.

Objectives

* Analyze authentication event logs.
* Detect repeated failed login attempts.
* Identify successful logins following failed attempts.
* Classify alerts based on severity.
* Generate and save security alerts.
* Document security incidents.

Technologies Used

* Python 3
* macOS Terminal
* Linux/Unix command-line concepts
* Markdown

Project Structure

Local-SOC-Log-Analyzer/
├── logs/
│   └── auth.log
├── src/
│   └── analyzer.py
├── reports/
│   ├── incident-001.md
│   └── alerts.log
└── README.md

Detection Logic

The analyzer uses the following training rules:

Condition	Severity
3 or more failed login attempts without a later successful login	MEDIUM
3 or more failed login attempts followed by a successful login	HIGH

Note: These are custom training thresholds, not universal SOC severity standards.

Sample Detection Results

User: ahmed
Source IP: 198.51.100.25
Failed Attempts: 4
Severity: HIGH
Successful Login After Failures: True

How to Run

1. Clone or download the repository.
2. Open the project directory.
3. Run the analyzer:

python3 src/analyzer.py

4. View the generated alerts:

cat reports/alerts.log

Incident Documentation

An example incident report is available in:

reports/incident-001.md

Project Scope and Limitations

* Uses simulated authentication logs.
* Runs locally without a SIEM platform.
* Uses a basic detection threshold.
* Does not perform real-time monitoring.
* Alerts require further investigation before confirming a security breach.

Learning Outcomes

This project demonstrates beginner-level skills in:

* Security Log Analysis
* Basic Detection Engineering
* Python Scripting
* Security Alert Classification
* Initial Incident Investigation
* Incident Reporting

Disclaimer

This project is developed for educational purposes using simulated security events and does not monitor real systems.

Author

Cybersecurity Diploma Graduate | Aspiring SOC Analyst L1
