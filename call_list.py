import csv


def get_priority(row):
    segment = row["segment"].strip()
    balance = float(row["balance_lakhs"])
    bal_change = float(row["balance_change_pct"])
    kyc_days = int(row["kyc_days_left"])
    days_since_call = int(row["days_since_call"])
    has_od = row["has_overdraft"].strip().lower()
    has_fd = row["has_fd"].strip().lower()

    # Rule 1: Compliance and retention come first
    if kyc_days <= 30 or bal_change <= -20:
        reasons = []
        if kyc_days <= 30:
            reasons.append(f"KYC due in {kyc_days} days")
        if bal_change <= -20:
            reasons.append(f"Balance dropped {abs(bal_change):g}%")
        return "HIGH", 1, "; ".join(reasons), "Retention / compliance call first"

    # Rule 2: Overdue follow-up or clear product gap
    if days_since_call >= 30:
        reason = f"No contact in {days_since_call} days"
        if balance >= 50 and has_fd == "no":
            action = "Check-in + pitch Sweep-in FD / Wealth"
        else:
            action = "Schedule routine relationship review"
        return "MEDIUM", 2, reason, action

    if segment == "Business Banking" and has_od == "no":
        return (
            "MEDIUM",
            2,
            "MSME account without Overdraft facility",
            "Pitch InstaBIZ Working Capital Overdraft",
        )

    # Rule 3: Healthy and recently contacted
    return "LOW", 3, "Account healthy and recently contacted", "No urgent action"


def sort_key(item):
    # Higher urgency first; within the same tier, larger balances first
    return (item["rank"], -float(item["balance_lakhs"]))


def main():
    results = []
    high_count = 0
    medium_count = 0
    low_count = 0
    kyc_urgent = 0
    overdue_calls = 0

    with open("clients.csv", mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            priority, rank, reason, action = get_priority(row)

            if priority == "HIGH":
                high_count += 1
            elif priority == "MEDIUM":
                medium_count += 1
            else:
                low_count += 1

            if int(row["kyc_days_left"]) <= 30:
                kyc_urgent += 1
            if int(row["days_since_call"]) >= 30:
                overdue_calls += 1

            results.append(
                {
                    "rank": rank,
                    "priority": priority,
                    "client_id": row["client_id"],
                    "name": row["name"],
                    "segment": row["segment"],
                    "balance_lakhs": row["balance_lakhs"],
                    "reason": reason,
                    "recommended_action": action,
                }
            )

    results.sort(key=sort_key)

    output_fields = [
        "priority",
        "client_id",
        "name",
        "segment",
        "balance_lakhs",
        "reason",
        "recommended_action",
    ]
    with open("todays_call_list.csv", mode="w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=output_fields)
        writer.writeheader()
        for item in results:
            row_to_write = {}
            for key in output_fields:
                row_to_write[key] = item[key]
            writer.writerow(row_to_write)

    print("=== Morning Manager Summary ===")
    print(f"Total clients       : {len(results)}")
    print(f"High priority calls : {high_count}")
    print(f"Medium priority     : {medium_count}")
    print(f"Low priority        : {low_count}")
    print(f"KYC due <= 30 days  : {kyc_urgent}")
    print(f"No call >= 30 days  : {overdue_calls}")
    print("Saved ranked list to todays_call_list.csv")


if __name__ == "__main__":
    main()
