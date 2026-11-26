
import re

from config import get_chat_model
from datetime import datetime
from agents.query_classifier import classify_query
from agents.weather_agent import weather_agent

from rag.retriever import retrieve_documents
from rag.query_rewriter import rewrite_question
from rag.evidence_extractor import extract_local_evidence

from memory.conversation_memory import save_memory, load_memory
from tools.web_search import web_search


# Initialize local LLM
# Initialize selected AI model (Ollama or Groq)
llm = get_chat_model(temperature=0)

CURRENT_DATE = datetime.now().strftime("%B %d, %Y")
CURRENT_MONTH = datetime.now().strftime("%B %Y")

WEATHER_DESTINATIONS = [
    "munnar",
    "kochi",
    "wayanad",
    "alleppey",
    "alappuzha",
    "thekkady",
    "kovalam",
    "varkala",
    "kozhikode",
    "calicut",
    "kannur",
    "thalassery",
    "thalaserry",
    "kumarakom",
    "vagamon",
    "kasaragod",
    "athirappilly"
]


def is_follow_up(question):

    phrases = [
        "there",
        "that place",
        "those places",
        "they",
        "this destination",
        "that destination",
        "what about",
        "tell me more",
        "more information"
    ]

    question = question.lower()

    return any(
        re.search(r"\b" + re.escape(phrase) + r"\b", question)
        for phrase in phrases
    )


def prepare_web_query(question):

    question = re.sub(
        r"\bthis month\b",
        CURRENT_MONTH,
        question,
        flags=re.IGNORECASE
    )

    question = re.sub(
        r"\bcurrent month\b",
        CURRENT_MONTH,
        question,
        flags=re.IGNORECASE
    )

    return question


def filter_web_results(results, question):

    filtered_results = []

    months = [
        "january", "february", "march",
        "april", "may", "june",
        "july", "august", "september",
        "october", "november", "december"
    ]

    target_month = None

    for month in months:

        if month in question.lower():
            target_month = month
            break

    for result in results:

        title = result.get("title", "").lower()

        if target_month:

            other_months = [
                month for month in months
                if month != target_month
            ]

            if any(month in title for month in other_months):

                print(
                    "Skipping mismatched result:",
                    result.get("title", "")
                )

                continue

        filtered_results.append(result)

    return filtered_results


def build_web_context(results):

    context = ""

    for index, result in enumerate(results[:5], start=1):

        context += f"""
WEB SOURCE {index}

Title: {result.get('title', '')}

Content:
{result.get('content', '')[:1200]}

URL: {result.get('url', '')}

-------------------------
"""

    return context


def filter_local_evidence(local_context, question):

    # Match a destination mentioned in the question
    destination_pattern = r"\b(" + "|".join(
        re.escape(place)
        for place in sorted(
            WEATHER_DESTINATIONS,
            key=len,
            reverse=True
        )
    ) + r")\b"

    destination_match = re.search(
        destination_pattern,
        question,
        re.IGNORECASE
    )

    if not destination_match:
        return local_context

    requested_destination = destination_match.group(1).lower()

    # Separate the extracted destination sections
    sections = re.split(
        r"(?=DESTINATION: )",
        local_context
    )

    matching_sections = []

    for section in sections:

        heading_match = re.match(
            r"\s*DESTINATION:\s*(.+)",
            section
        )

        if not heading_match:
            continue

        section_destination = heading_match.group(1).strip().lower()

        if section_destination == requested_destination:
            matching_sections.append(section.strip())

    if matching_sections:
        return "\n\n".join(matching_sections)

    return (
        f"No local evidence found for "
        f"{requested_destination.title()}."
    )


def rag_chain(question):

    # 1. Load conversation history
    history = load_memory()

    # 2. Rewrite follow-up questions
    if is_follow_up(question):

        rewritten_question = rewrite_question(
            question,
            history
        )

    else:

        rewritten_question = question

    print("\nRewritten Question:", rewritten_question)

    # 3. Classify query
    query_type = classify_query(rewritten_question)

    print("\nQuery Classification:", query_type)

    # 4. Weather agent
    if query_type == "WEATHER":

        print("\nFetching live weather data...")

        destination = None

        for place in WEATHER_DESTINATIONS:

            if re.search(
                r"\b" + re.escape(place) + r"\b",
                rewritten_question.lower()
            ):

                destination = place
                break

        if destination:

            weather_report = weather_agent(destination)

            save_memory(question, weather_report)

            return weather_report

        return (
            "Which destination in Kerala would you like the weather for? "
            "For example: Munnar, Kochi, Wayanad or Thalassery."
        )

    # 5. Local RAG retrieval
    local_context = ""

    if query_type in ["LOCAL", "BOTH"]:

        print("\nSearching local documents...")

        documents = retrieve_documents(
            rewritten_question,
            k=4
        )

        if documents:

            # Extract structured destination evidence
            local_context = extract_local_evidence(documents)

            # Filter evidence for the requested destination
            local_context = filter_local_evidence(
                local_context,
                rewritten_question
            )

        else:

            local_context = "No relevant local evidence found."

        print("\nEXTRACTED LOCAL EVIDENCE:")
        print("-------------------------")
        print(local_context)

    else:

        print("\nSkipping local document search.")

    # 6. Live web search
    search_results = []
    web_context = ""

    if query_type in ["WEB", "BOTH"]:

        print("\nSearching the live internet...")

        web_query = prepare_web_query(rewritten_question)

        print("\nLive Search Query:", web_query)

        search_results = web_search(web_query)

        search_results = filter_web_results(
            search_results,
            web_query
        )

        web_context = build_web_context(search_results)

        if not web_context:

            web_context = "No relevant web results found."

    else:

        print("\nSkipping live web search.")

    # 7. Evidence-based prompt
    prompt = f"""
You are a careful Kerala tourism assistant.

CURRENT DATE: {CURRENT_DATE}
CURRENT MONTH: {CURRENT_MONTH}

USER QUESTION:
{rewritten_question}

LOCAL DOCUMENT EVIDENCE:
{local_context if local_context else "Not searched."}

LIVE WEB EVIDENCE:
{web_context if web_context else "Not searched."}

STRICT RULES:

1. Answer the user's actual question.

2. Use only the supplied evidence for factual claims.

3. Never invent destinations, attractions, activities,
   prices, weather, events or travel conditions.

4. Keep every attraction under its correct destination.

5. If the question asks about one destination,
   answer only about that destination.

6. Local documents do not prove current weather
   or seasonal suitability.

7. Use live web evidence for current information.

8. Do not make November weather claims without evidence.

9. Do not use information about another month as
   November-specific evidence.

10. If information is missing, clearly say so.

11. Do not invent source names or URLs.

12. Do not claim hotels are available unless the
    supplied evidence confirms availability.

13. Avoid repeating destinations and attractions.

14. Use simple English and concise bullet points.

ANSWER STRUCTURE:

1. Brief introduction.
2. Relevant destinations or attractions.
3. Activities supported by evidence, if requested.
4. Current information, only when supported.
5. Limitations, if necessary.

Generate a factual and useful answer.
"""

    # 8. Generate answer
    response = llm.invoke(prompt)

    answer = response.content.strip()

    # 9. Attach live web source URLs
    if search_results:

        answer += "\n\nLIVE WEB SOURCES:\n"

        for result in search_results[:5]:

            answer += (
                f"\n- {result.get('title', 'Source')}: "
                f"{result.get('url', '')}"
            )

    # 10. Save conversation
    save_memory(question, answer)

    return answer


if __name__ == "__main__":

    print("\nHYBRID RAG + LIVE WEB SEARCH TRAVEL ASSISTANT")
    print("---------------------------------------------")

    while True:

        question = input("\nYou: ")

        if question.lower().strip() in ["exit", "quit", "bye"]:

            print("\nTravel Assistant: Goodbye!")
            break

        answer = rag_chain(question)

        print("\nTravel Assistant:", answer)
