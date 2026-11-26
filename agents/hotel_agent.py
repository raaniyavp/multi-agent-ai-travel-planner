
from config import get_chat_model

# Initialize selected AI model (Ollama or Groq)
llm = get_chat_model(temperature=0)


def hotel_agent(destination, budget, travelers, preference, nights=3):

    # Validate inputs
    try:
        budget = float(budget)
        travelers = int(travelers)
        nights = int(nights)
    except (ValueError, TypeError):
        return "Error: Please provide valid budget, traveler count and nights."

    if budget <= 0:
        return "Error: Hotel budget must be greater than zero."

    if travelers <= 0:
        return "Error: Number of travelers must be greater than zero."

    if nights <= 0:
        return "Error: Number of nights must be greater than zero."

    if not destination or not str(destination).strip():
        return "Error: Please provide a destination."

    if not preference:
        preference = "Comfortable accommodation"

    destination = str(destination).strip()

    # Calculate approximate nightly budget
    nightly_budget = budget / nights

    prompt = f"""
    You are a hotel accommodation planning assistant.

    Destination: {destination}
    Total hotel budget: Rs. {budget}
    Number of travelers: {travelers}
    Number of nights: {nights}
    Hotel preference: {preference}

    Suggest accommodation TYPES suitable for this trip.

    You may suggest:
    - Budget hotels
    - Homestays
    - Resorts
    - Guest houses
    - Nature stays

    For each option, explain:
    1. Type of accommodation
    2. Suitable location or area
    3. Facilities to look for
    4. Why it suits the traveler

    IMPORTANT RULES:

    - Do not invent real hotel names.
    - Do not invent hotel addresses.
    - Do not claim that accommodation is available.
    - Do not invent verified prices or facilities.
    - Do not claim that a booking has been made.
    - Treat all suggestions as general planning guidance.
    - Keep suggestions appropriate for the user's budget.
    - Use simple English.
    """

    response = llm.invoke(prompt)

    report = f"""
HOTEL AND ACCOMMODATION SUGGESTIONS
===================================

Destination: {destination}
Number of Travelers: {travelers}
Number of Nights: {nights}
Total Hotel Budget: Rs. {budget:,.2f}

Approximate Nightly Budget:
Rs. {nightly_budget:,.2f}

"""

    report += response.content.strip()

    report += """

IMPORTANT NOTICE:

These are AI-generated accommodation type suggestions,
not verified hotel listings.

Hotel names, actual prices, facilities and availability
must be checked through hotel booking websites before booking.
"""

    return report


if __name__ == "__main__":

    result = hotel_agent(
        destination="Munnar, Kerala",
        budget=10000,
        travelers=2,
        preference="Budget-friendly hotels with mountain views"
    )

    print("\nHOTEL AGENT RESPONSE:\n")
    print(result)
