# Daily Client Call-List Prioritizer

A lightweight, pure-Python tool built for Relationship Managers and Manager-level portfolio reviews across **Wholesale Banking**, **Business Banking**, **Private Banking**, and **Wealth & Trade** accounts.

Instead of working through a client sheet manually each morning, it reads a portfolio CSV (`clients.csv`), prints a quick summary in the terminal, and generates a ranked, action-ready call list (`todays_call_list.csv`).

## Priority Logic

The rules reflect a **Fair to Bank, Fair to Customer** and **Risk & Compliance** mindset—urgent compliance or retention flags take priority over sales pitches:

1. **HIGH** — KYC due within 30 days **or** balance dropped by 20% or more → `Retention / compliance call first`
2. **MEDIUM** — No contact in 30+ days (with a Sweep-in FD / Wealth prompt if balance >= 50L and no FD) **or** Business Banking client without an Overdraft facility → `Check-in + pitch Sweep-in FD / Wealth`, `Schedule routine relationship review`, or `Pitch InstaBIZ Working Capital Overdraft`
3. **LOW** — Healthy and recently contacted → `No urgent action`

Within the same priority tier, larger-balance accounts are ranked first.

## Project Structure

```text
client-call-list-prioritizer/
├── clients.csv              # Sample portfolio dataset (12 mock accounts)
├── call_list.py             # Rule-based prioritization and CSV export script
├── todays_call_list.csv     # Generated output after running call_list.py
├── .gitignore               # Ignores macOS and Python cache files
└── README.md                # Project documentation
```

## Requirements

- Python 3 (uses only the built-in `csv` module—no external packages needed).

## How to Run

```bash
python3 call_list.py
```

## Sample Terminal Output

```text
=== Morning Manager Summary ===
Total clients       : 12
High priority calls : 5
Medium priority     : 5
Low priority        : 2
KYC due <= 30 days  : 4
No call >= 30 days  : 4
Saved ranked list to todays_call_list.csv
```

## Sample Ranked Output (`HIGH` Priority Rows)

| Priority | Client ID | Name | Segment | Balance (Lakhs) | Reason | Recommended Action |
| --- | --- | --- | --- | --- | --- | --- |
| HIGH | C008 | Verma Holdings | Private Banking | 210 | KYC due in 18 days | Retention / compliance call first |
| HIGH | C011 | Lakshmi Jewellers | Wealth & Trade | 95 | KYC due in 28 days | Retention / compliance call first |
| HIGH | C005 | Surya Exports | Wealth & Trade | 40 | KYC due in 20 days | Retention / compliance call first |
| HIGH | C007 | Narmada Logistics | Business Banking | 32 | Balance dropped 22% | Retention / compliance call first |
| HIGH | C001 | Kiran Traders | Business Banking | 18 | KYC due in 10 days; Balance dropped 25% | Retention / compliance call first |