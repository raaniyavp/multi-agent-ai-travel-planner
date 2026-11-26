
from langchain_ollama import ChatOllama


# Initialize local AI model
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0.3
)


def hotel_agent(destination, budget, travelers, preference, nights=3):

    # Validate inputs
    if budget <= 0:
        return "Error: Accommodation budget must be greater than zero."

    if travelers <= 0:
        return "Error: Number of travelers must be greater than zero."

    if nights <= 0:
        return "Error: Number of nights must be greater than zero."

    # Calculate accommodation budget per night
    nightly_budget = budget / nights

    # Calculate approximate budget per person per night
    per_person_budget = nightly_budget / travelers

    prompt = f"""
    You are a helpful travel accommodation advisor.

    Suggest suitable types of accommodation for the following trip.

    Destination: {destination}
    Number of travelers: {travelers}
    Number of nights: {nights}

    Total accommodation budget: Rs. {budget:.2f}
    Accommodation budget per night: Rs. {nightly_budget:.2f}
    Approximate budget per person per night: Rs. {per_person_budget:.2f}

    Accommodation preference: {preference}

    Instructions:

    1. Suggest suitable accommodation types based on the budget.
    2. Consider the traveler's accommodation preference.
    3. Suggest options such as budget hotels, homestays,
       guesthouses, resorts or mountain-view stays when suitable.
    4. Explain the advantages of each accommodation type.
    5. Keep suggestions within the available budget.
    6. Do not invent hotel names, addresses, phone numbers or prices.
    7. Do not claim that rooms are available.
    8. Clearly mention that these are AI-generated suggestions
       and actual prices and availability must be verified.

    Provide a clear and organized answer.
    """

    try:
        response = llm.invoke(prompt)
        return response.content

    except Exception as error:
        return f"Hotel agent error: {error}"


if __name__ == "__main__":

    print("\nHOTEL RECOMMENDATION AGENT")
    print("-------------------------")

    result = hotel_agent(
        destination="Munnar",
        budget=7500,
        travelers=2,
        preference="Budget-friendly mountain-view stays",
        nights=2
    )

    print(result)
