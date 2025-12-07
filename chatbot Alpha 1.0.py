import re
import random

# Massively expanded word library with many more categories
WORD_LIBRARY = {
    "greetings": [
        "hello", "hi", "hey", "greetings", "yo", "good morning", "good afternoon", "good evening", "hiya", "sup", "what’s up"
    ],
    "farewells": [
        "bye", "goodbye", "see you", "farewell", "later", "take care", "good night", "see ya", "peace"
    ],
    "positive": [
        "good", "great", "awesome", "nice", "amazing", "cool", "fantastic", "wonderful", "excellent", "perfect", "beautiful", "happy", "outstanding", "marvelous"
    ],
    "negative": [
        "bad", "terrible", "awful", "sad", "angry", "upset", "horrible", "disappointed", "miserable", "frustrated", "angsty", "depressed", "hurt"
    ],
    "questions": [
        "what", "why", "how", "where", "when", "who", "can", "could", "should", "is", "do", "does"
    ],
    "complaints": [
        "problem", "issue", "difficulty", "frustrating", "annoying", "bothering", "challenge", "struggle", "hard", "trouble"
    ],
    "thanks": [
        "thank you", "thanks", "appreciate", "grateful", "thanks a lot", "many thanks", "much appreciated"
    ],
    "emotions": [
        "happy", "sad", "angry", "excited", "nervous", "tired", "confused", "scared", "hopeful", "surprised", "guilty", "calm", "relieved", "worried", "jealous"
    ],
    "weather": [
        "rain", "sunny", "cloudy", "cold", "hot", "snow", "windy", "storm", "foggy", "thunderstorm", "hail", "muggy", "humid", "clear sky"
    ],
    "activities": [
        "reading", "swimming", "running", "hiking", "cycling", "gaming", "watching TV", "working out", "yoga", "meditating", "cooking", "cleaning", "dancing", "singing"
    ],
    "foods": [
        "pizza", "burger", "sushi", "pasta", "salad", "sandwich", "cake", "ice cream", "chocolate", "cookies", "fruit", "vegetables", "steak", "chicken", "fish", "soup"
    ],
    "sports": [
        "soccer", "basketball", "tennis", "baseball", "football", "golf", "swimming", "hockey", "volleyball", "running", "cycling", "gymnastics", "cricket", "rugby"
    ],
    "locations": [
        "New York", "London", "Paris", "Tokyo", "Berlin", "Sydney", "Rome", "Los Angeles", "San Francisco", "Barcelona", "Amsterdam", "Dubai", "Istanbul", "Cairo"
    ],
    "animals": [
        "dog", "cat", "fish", "bird", "elephant", "tiger", "lion", "dolphin", "giraffe", "koala", "panda", "kangaroo", "rabbit", "horse", "wolf", "zebra"
    ],
    "technology": [
        "computer", "phone", "tablet", "laptop", "AI", "internet", "social media", "website", "cloud", "software", "hardware", "coding", "programming", "smartphone", "virtual reality", "augmented reality"
    ],
    "random facts": [
        "did you know", "interesting fact", "fun fact", "funny", "random", "did you realize", "strange", "weird", "amazing", "incredible"
    ],
    "preferences": [
        "like", "love", "hate", "prefer", "enjoy", "dislike", "favorite", "least favorite", "prefer", "want", "wish", "hope"
    ],
    "commands": [
        "tell me a joke", "give me a fun fact", "sing", "play music", "tell a story", "tell me something interesting", "show me something cool", "give me a quote"
    ]
}

# Weather-related responses (simplified for example)
weather_responses = [
    "It's sunny and warm today!",
    "Looks like it's going to rain. You might want to grab an umbrella!",
    "It's cloudy with a chance of showers.",
    "The weather is pretty cold. You should bundle up!",
    "It's a bit windy outside today, hold on to your hat!",
    "The forecast says a thunderstorm is coming, stay safe!"
]

# Math calculation function (now supports negative numbers)
def calculate_math_expression(expression: str) -> str:
    try:
        # Remove unwanted characters and evaluate the expression
        result = eval(expression)
        return f"The result is: {result}"
    except Exception as e:
        return "Sorry, I couldn't understand the math expression."

# AI response function
def simple_ai_response(user_input: str) -> str:
    text = user_input.lower()

    # Search for keywords in the user's message
    if any(word in text for word in WORD_LIBRARY["greetings"]):
        return "Hello! How are you today?"

    if any(word in text for word in WORD_LIBRARY["farewells"]):
        return "Goodbye! Hope to talk again soon."

    if any(word in text for word in WORD_LIBRARY["positive"]):
        return "That's awesome to hear!"

    if any(word in text for word in WORD_LIBRARY["negative"]):
        return "I'm sorry you're feeling that way."

    if any(word in text for word in WORD_LIBRARY["complaints"]):
        return "Oh no, sounds like you're having a rough time. How can I help?"

    if any(word in text for word in WORD_LIBRARY["thanks"]):
        return "You're welcome! Glad I could help."

    if any(word in text for word in WORD_LIBRARY["emotions"]):
        return "I see you're feeling something. Want to talk about it?"

    if any(word in text for word in WORD_LIBRARY["weather"]):
        return random.choice(weather_responses)  # Randomly select a weather response

    if any(word in text for word in WORD_LIBRARY["activities"]):
        return "Sounds like you're into some activities! What do you enjoy doing most?"

    if any(word in text for word in WORD_LIBRARY["foods"]):
        return "Mmm, food! What's your favorite dish?"

    if any(word in text for word in WORD_LIBRARY["sports"]):
        return "Nice! Do you play any sports? What's your favorite?"

    if any(word in text for word in WORD_LIBRARY["locations"]):
        return "That’s a great place! Have you been there?"

    if any(word in text for word in WORD_LIBRARY["animals"]):
        return "I love animals too! Do you have any pets?"

    if any(word in text for word in WORD_LIBRARY["technology"]):
        return "Ah, tech! Are you into gadgets?"

    if any(word in text for word in WORD_LIBRARY["random facts"]):
        return "Did you know? The Eiffel Tower can grow by up to 15 cm in the summer due to thermal expansion of the metal!"

    if any(word in text for word in WORD_LIBRARY["preferences"]):
        return "Oh, I see! What’s your favorite thing in that category?"

    if any(word in text for word in WORD_LIBRARY["commands"]):
        return "Alright, I can do that! What would you like me to do?"

    # Detect math expressions (if user asks for math calculations)
    math_expression = re.search(r'[-+]?\d*\.\d+|\d+', user_input)
    if math_expression:
        return calculate_math_expression(user_input)

    # Detecting questions
    if any(text.startswith(q) for q in WORD_LIBRARY["questions"]):
        return "That's an interesting question! Let me think..."

    # Default response if no keywords match
    return "Sorry, I don’t understand that yet."

# ---------------------------------------------------
# Interactive loop - AI responds to user messages
# ---------------------------------------------------
if __name__ == "__main__":
    print("Simple AI: Version ALPHA 1.0")
    print("Simple AI: Type something! (type 'quit' to exit)")

    while True:
        user = input("> ")

        if user.lower() in ("quit", "exit"):
            print("AI: Bye!")
            break

        reply = simple_ai_response(user)
        print("AI:", reply)
