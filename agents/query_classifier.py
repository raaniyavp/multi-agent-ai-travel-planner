
def classify_query(question):

    question = question.lower()

    # 1. Weather-related questions
    weather_keywords = [
        "weather",
        "temperature",
        "rainfall",
        "humidity",
        "forecast",
        "will it rain",
        "is it raining"
    ]

    if any(keyword in question for keyword in weather_keywords):
        return "WEATHER"

    # 2. Questions requiring BOTH local and live information
    both_keywords = [
        "best time to visit",
        "best places this month",
        "plan a trip",
        "plan my trip",
        "travel itinerary",
        "trip plan",
        "trip cost",
        "travel budget",
        "five-day trip",
        "five day trip",
        "days trip",
        "day trip",
        "itinerary"
    ]

    if any(keyword in question for keyword in both_keywords):
        return "BOTH"

    if "best places" in question and "this month" in question:
        return "BOTH"

    # 3. Current internet information
    web_keywords = [
        "hotel availability",
        "available hotels",
        "hotel prices",
        "current price",
        "latest",
        "today",
        "tomorrow",
        "this week",
        "this month",
        "live",
        "open now",
        "traffic",
        "road conditions",
        "travel restrictions",
        "events today"
    ]

    if any(keyword in question for keyword in web_keywords):
        return "WEB"

    # 4. Default: local documents
    return "LOCAL"


if __name__ == "__main__":

    test_questions = [
        "What are the attractions in Munnar?",
        "What is the current weather in Kerala?",
        "What is the weather in Kochi?",
        "Will it rain in Wayanad tomorrow?",
        "Suggest the best places to visit in Kerala this month.",
        "What is the history of Thalassery Fort?",
        "Are hotels available in Munnar this weekend?",
        "Plan a five-day trip to Kerala."
    ]

    for question in test_questions:

        print("\nQuestion:", question)
        print("Retrieval Method:", classify_query(question))
