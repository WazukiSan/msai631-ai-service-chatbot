from datetime import datetime
import random
import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

CAPABILITIES = [
    "greet the user",
    "explain capabilities",
    "answer chatbot/project questions",
    "provide mock weather",
    "show date and time",
    "respond to thanks",
    "analyze sentiment using Azure AI",
    "handle malformed input",
    "exit politely",
]

FAQ_RESPONSES = {
    "chatbot": "I am a traditional rule based chatbot enhanced with Azure AI sentiment analysis.",
    "traditional": "A traditional chatbot follows programmed rules and keyword matching rather than generating unrestricted responses.",
    "azure": "This chatbot uses Azure AI Language Service for sentiment analysis.",
    "lifecycle": "The chatbot lifecycle includes planning, design, development, testing, deployment, evaluation, and maintenance.",
}

FALLBACKS = [
    "I did not understand that. Type help to see what I can do.",
    "Please use a supported command or type help.",
]

AZURE_KEY = os.getenv("AZURE_API_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")


def normalize(text):
    return " ".join(text.lower().strip().split())


def get_sentiment(text):
    client = TextAnalyticsClient(
        endpoint=AZURE_ENDPOINT,
        credential=AzureKeyCredential(AZURE_KEY)
    )

    result = client.analyze_sentiment([text])[0]

    return (
        f"Sentiment: {result.sentiment}\n"
        f"Positive: {result.confidence_scores.positive:.2f}\n"
        f"Neutral: {result.confidence_scores.neutral:.2f}\n"
        f"Negative: {result.confidence_scores.negative:.2f}"
    )


def get_response(user_text):
    text = normalize(user_text)

    if not text:
        return "I received an empty message. Please type a question or type help."

    if text in {"quit", "exit"}:
        return "Goodbye. Thank you for testing the Azure AI chatbot."

    if any(word in text for word in ["hello", "hi", "hey"]):
        return "Hello. I am a traditional chatbot enhanced with Azure AI."

    if "help" in text:
        items = "\n".join(f"{i+1}. {item}" for i, item in enumerate(CAPABILITIES))
        return f"Here are my capabilities:\n{items}"

    if text.startswith("analyze "):
        phrase = user_text.split(" ", 1)[1]
        return get_sentiment(phrase)

    if "weather" in text:
        return "I cannot access live weather, but I can provide a mock response."

    if "date" in text or "time" in text:
        return f"The current system date and time is {datetime.now().strftime('%B %d, %Y at %I:%M %p')}."

    if "thank" in text:
        return "You are welcome."

    for keyword, response in FAQ_RESPONSES.items():
        if keyword in text:
            return response

    return random.choice(FALLBACKS)


print("Azure AI Service Chatbot")
print("Type help for capabilities or exit to quit.")

while True:
    user_text = input("You: ")
    response = get_response(user_text)
    print(f"Bot: {response}")

    if normalize(user_text) in {"quit", "exit"}:
        break
