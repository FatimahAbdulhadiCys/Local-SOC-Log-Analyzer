# Local SOC Log Analyzer

A beginner-friendly cybersecurity project that simulates basic Security Operations Center (SOC) Level 1 monitoring and authentication log analysis using Python.

## Project Overview

This project analyzes authentication logs to identify suspicious login activity, detect repeated failed login attempts, and generate security alerts based on predefined detection rules.

It simulates a basic SOC analyst workflow, from log analysis to initial security alert classification.

## Objectives

- Analyze authentication event logs.
- Detect repeated failed login attempts.
- Identify successful logins following failed attempts.
- Classify suspicious activity based on severity.
- Generate and save security alerts.
- Document security incidents.

## Technologies Used

- Python 3
- macOS Terminal
- Linux/Unix command-line concepts
- Git and GitHub
- Markdown

## Project Structure

```text
Local-SOC-Log-Analyzer/
├── logs/
│   └── auth.log
├── reports/
│   ├── alerts.log
│   └── incident-001.md
├── src/
│   └── analyzer.py
├── .gitignore
└── README.md
```

## Detection Logic

The analyzer uses a threshold of 3 failed login attempts.

| Detection Condition | Severity |
|---|---|
| 3 or more failed attempts without a later successful login | MEDIUM |
| 3 or more failed attempts followed by a successful login | HIGH |

Note: These are custom training thresholds, not universal SOC severity standards.

## Sample Detection Results

### Scenario 1: High Severity

- User: ahmed
- Source IP: 198.51.100.25
- Failed Attempts: 4
- Severity: HIGH
- Successful Login After Failures: True

### Scenario 2: Medium Severity

- User: layla
- Source IP: 203.0.113.20
- Failed Attempts: 3
- Severity: MEDIUM
- Successful Login After Failures: False

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/FatimahAbdulhadiCys/Local-SOC-Log-Analyzer.git
```

2. Open the project directory:

```bash
cd Local-SOC-Log-Analyzer
```

3. Run the analyzer:

```bash
python3 src/analyzer.py
```

4. View the generated security alerts:

```bash
cat reports/alerts.log
```

## Incident Reporting

An example incident report is available in:

`reports/incident-001.md`

## Project Scope and Limitations

- Uses simulated authentication logs.
- Runs locally without a SIEM platform.
- Uses a basic detection threshold.
- Does not perform real-time monitoring.
- Alerts require further investigation before confirming a security breach.

## Learning Outcomes

This project demonstrates beginner-level skills in:

- Security Log Analysis
- Basic Detection Engineering
- Python Scripting
- Security Alert Classification
- Initial Incident Investigation
- Incident Reporting
- Git and GitHub

## Disclaimer

This project is developed for educational purposes using simulated security events and does not monitor real systems.

## Author

Cybersecurity Diploma Graduate | Aspiring SOC Analyst L1
