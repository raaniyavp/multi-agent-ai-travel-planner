
from config import get_chat_model

# Initialize selected AI model (Ollama or Groq)
llm = get_chat_model(temperature=0)


def rewrite_question(question, conversation_history):

    history_text = ""

    for chat in conversation_history[-5:]:
        history_text += (
            f"User: {chat['user']}\n"
            f"Assistant: {chat['assistant']}\n"
        )

    prompt = f"""
    Read the conversation carefully.

    Previous conversation:
    {history_text}

    Latest question:
    {question}

    Rewrite the latest question as a complete question.

    IMPORTANT:
    - "there" refers to the destination mentioned earlier.
    - Do not say the question is unclear.
    - Do not answer the question.
    - Return only one rewritten question.

    Rewritten question:
    """

    response = llm.invoke(prompt)

    return response.content.strip()


if __name__ == "__main__":

    history = [
        {
            "user": "I want to visit Munnar.",
            "assistant": "Munnar is a beautiful hill station in Kerala."
        },
        {
            "user": "I am interested in trekking.",
            "assistant": "Munnar offers opportunities for trekking."
        }
    ]

    question = "What activities can I do there?"

    rewritten = rewrite_question(question, history)

    print("\nORIGINAL QUESTION:")
    print(question)

    print("\nREWRITTEN QUESTION:")
    print(rewritten)
