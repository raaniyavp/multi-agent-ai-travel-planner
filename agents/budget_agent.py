
def budget_agent(destination, days, travelers, budget):
    """
    Create a mathematically accurate travel budget estimate.

    Python performs all calculations to avoid LLM arithmetic errors.
    """

    # Validate inputs
    try:
        days = int(days)
        travelers = int(travelers)
        budget = float(budget)
    except (ValueError, TypeError):
        return "Error: Days, travelers and budget must be valid numbers."

    if days <= 0:
        return "Error: Number of days must be greater than zero."

    if travelers <= 0:
        return "Error: Number of travelers must be greater than zero."

    if budget <= 0:
        return "Error: Budget must be greater than zero."

    if not destination or not str(destination).strip():
        return "Error: Please provide a destination."

    # Budget allocation percentages
    allocations = {
        "Accommodation": 30,
        "Food": 25,
        "Transportation": 25,
        "Activities and sightseeing": 15,
        "Miscellaneous": 5
    }

    # Calculate each category in paise to avoid rounding errors
    total_paise = round(budget * 100)

    amounts = {
        category: round(total_paise * percentage / 100)
        for category, percentage in allocations.items()
    }

    # Correct any rounding difference
    difference = total_paise - sum(amounts.values())

    amounts["Miscellaneous"] += difference

    # Calculate group and per-person estimates
    total_budget = total_paise / 100
    per_person = total_budget / travelers
    per_day = total_budget / days

    # Generate report
    report = f"""
TRAVEL BUDGET ESTIMATE
======================

Destination: {str(destination).title()}
Number of Days: {days}
Number of Travelers: {travelers}

Total Group Budget: Rs. {total_budget:,.2f}
Budget Per Person: Rs. {per_person:,.2f}
Average Group Budget Per Day: Rs. {per_day:,.2f}

BUDGET BREAKDOWN
----------------
"""

    for category, amount in amounts.items():

        percentage = allocations[category]

        report += (
            f"{category}: Rs. {amount / 100:,.2f} "
            f"({percentage}%)\n"
        )

    allocated_total = sum(amounts.values()) / 100

    report += f"""
----------------
Total Allocated: Rs. {allocated_total:,.2f}
Remaining Budget: Rs. {total_budget - allocated_total:,.2f}

IMPORTANT NOTES:
- This is an approximate budget allocation.
- Actual costs depend on travel dates and preferences.
- Hotel prices and transport fares are not verified live prices.
- The allocation percentages can be adjusted according to
  the traveler's requirements.
"""

    return report


# Test the Budget Agent
if __name__ == "__main__":

    result = budget_agent(
        destination="Kerala",
        days=5,
        travelers=2,
        budget=25000
    )

    print(result)
