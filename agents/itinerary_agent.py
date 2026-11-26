
from config import get_chat_model

# Initialize selected AI model (Ollama or Groq)
llm = get_chat_model(temperature=0.3)


def itinerary_agent(destination, days, budget, interests):

    # Validate inputs
    try:
        days = int(days)
        budget = float(budget)
    except (ValueError, TypeError):
        return "Error: Days and budget must be valid numbers."

    if days <= 0:
        return "Error: Number of days must be greater than zero."

    if budget <= 0:
        return "Error: Budget must be greater than zero."

    if not destination or not str(destination).strip():
        return "Error: Please provide a destination."

    if not interests:
        interests = "General sightseeing and relaxation"

    destination = str(destination).strip()

    prompt = f"""
    You are a professional travel itinerary planner.

    Create a personalized travel itinerary.

    Destination: {destination}
    Duration: {days} days
    Traveler Interests: {interests}

    For each day, provide:

    1. Morning activities
    2. Afternoon activities
    3. Evening activities
    4. Places to visit
    5. Food recommendations

    IMPORTANT INSTRUCTIONS:

    - Organize activities day by day.
    - Match activities with the traveler's interests.
    - Avoid scheduling too many activities.
    - Consider travel time between locations.
    - Do not invent opening hours or current prices.
    - Do not calculate or mention daily expenses.
    - Do not calculate or mention the total trip cost.
    - Do not claim that hotels or tickets are booked.
    - Use simple English.

    Create exactly {days} days.

    Present the itinerary in a clear format.
    """

    response = llm.invoke(prompt)
    itinerary = response.content.strip()

    # Calculate budget allowance using Python
    total_paise = round(budget * 100)

    daily_base = total_paise // days
    remainder = total_paise % days

    daily_allowances = []

    for day in range(days):
        daily_amount = daily_base

        if day < remainder:
            daily_amount += 1

        daily_allowances.append(daily_amount)

    allocated_total = sum(daily_allowances)

    budget_report = f"""

TRIP BUDGET ALLOCATION
=====================

Destination: {destination}
Trip Duration: {days} days
Total Trip Budget: Rs. {total_paise / 100:,.2f}

DAILY BUDGET ALLOWANCE
---------------------
"""

    for index, amount in enumerate(daily_allowances, start=1):
        budget_report += (
            f"Day {index}: Rs. {amount / 100:,.2f}\n"
        )

    budget_report += f"""
---------------------
Total Allocated: Rs. {allocated_total / 100:,.2f}
Remaining Budget: Rs. {(total_paise - allocated_total) / 100:,.2f}

IMPORTANT NOTES:
- Daily amounts are planning allowances, not verified daily costs.
- Actual expenses depend on accommodation, food, transport
  and activities.
- Prices and availability have not been verified live.
- Adjust daily spending according to your travel needs.
"""

    return (
        "PERSONALIZED TRAVEL ITINERARY\n"
        "=============================\n\n"
        + itinerary
        + "\n\n"
        + budget_report
    )


if __name__ == "__main__":

    result = itinerary_agent(
        destination="Munnar, Kerala",
        days=3,
        budget=15000,
        interests="Nature, waterfalls, sightseeing and adventure"
    )

    print("\nTRAVEL ITINERARY:\n")
    print(result)
