
from config import get_chat_model

# Initialize selected AI model (Ollama or Groq)
llm = get_chat_model(temperature=0.3)


def destination_agent(destination, interests):

    prompt = f"""
    You are an expert travel destination assistant.

    Destination: {destination}
    User Interests: {interests}

    Suggest 5 interesting places to visit in this destination.

    For each place, explain:
    1. Place name
    2. Why it is famous
    3. Activities visitors can enjoy

    Give the answer in a clear and organized format.

    IMPORTANT:
    - Use simple English.
    - Do not invent places or claim unverified information.
    - Mention that visitors should verify current opening hours.
    """

    response = llm.invoke(prompt)

    return response.content


if __name__ == "__main__":

    result = destination_agent(
        destination="Kerala",
        interests="Nature, waterfalls and adventure"
    )

    print("\nDESTINATION AGENT RESPONSE:\n")
    print(result)
