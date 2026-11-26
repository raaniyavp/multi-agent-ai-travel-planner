
import json
from pathlib import Path


# Location where conversation history is stored
MEMORY_FILE = Path("memory/chat_history.json")


# Save conversation to JSON file
def save_memory(user_message, ai_response):

    conversation = []

    # Load existing conversation history
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            conversation = json.load(file)

    # Add new conversation
    conversation.append({
        "user": user_message,
        "assistant": ai_response
    })

    # Save updated conversation history
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(conversation, file, indent=4)

    print("Conversation saved successfully!")


# Load conversation history
def load_memory():

    if not MEMORY_FILE.exists():
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Clear conversation history
def clear_memory():

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file)

    print("Conversation history cleared!")


# Test the memory system
if __name__ == "__main__":

    print("\nSAVING CONVERSATIONS...\n")

    save_memory(
        "I want to visit Munnar.",
        "Great! Munnar is a beautiful hill station in Kerala."
    )

    save_memory(
        "I want to travel for 3 days.",
        "I'll remember your 3-day travel plan."
    )

    print("\nCONVERSATION HISTORY:\n")

    history = load_memory()

    for chat in history:
        print("User:", chat["user"])
        print("AI:", chat["assistant"])
        print()
