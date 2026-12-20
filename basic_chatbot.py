import re
import random
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    words = text.split()
    stopwords = ["is", "am", "are", "the", "a", "an", "to", "me", "my", "please", "can", "you"]
    filtered = [w for w in words if w not in stopwords]
    return text, filtered
def get_reply(user_input):
    full_text, words = clean_text(user_input)
    if any(w in words for w in ["hi", "hello", "hey", "namaste"]):
        return random.choice(["Hi!", "Hello! How can I help you?", "Hey there!"])
    elif "how are you" in full_text or "how r u" in full_text:
        return random.choice(["I'm fine, thanks!", "Doing great, thank you! How about you?"])
    elif any(w in words for w in ["fine", "good", "great", "awesome"]):
        return "That's nice to hear!"
    elif "your name" in full_text or "who are you" in full_text:
        return "I am a simple Python chatbot."
    elif "who made" in full_text or "creator" in full_text:
        return "I was created as a Python internship task."
    elif "python" in words:
        return "Python is a beginner-friendly programming language used in AI, automation, and web apps."
    elif "ai" in words or "nlp" in words:
        return "I use basic NLP steps like text cleaning, tokenization, and keyword matching."
    elif "joke" in words:
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "Why was the Python programmer sad? Because they did not get the right indentation."
        ])
    elif "help" in words or "what do" in full_text:
        return "Try saying hello, asking how I am, asking about Python or AI, asking for a joke, or typing bye to exit."
    elif "morning" in words:
        return "Good morning! Have a nice day."
    elif "afternoon" in words:
        return "Good afternoon!"
    elif "evening" in words:
        return "Good evening!"
    elif "night" in words:
        return "Good night!"
    elif any(w in words for w in ["thanks", "thank", "thx"]):
        return random.choice(["You're welcome!", "No problem!", "Happy to help!"])
    elif any(w in words for w in ["ok", "okay", "cool", "nice"]):
        return "Glad you like it!"
    elif any(w in words for w in ["bye", "exit", "quit", "goodbye"]):
        return "Goodbye!"
    else:
        return random.choice([
            "Sorry, I didn't understand that.",
            "I'm still learning. Try asking something else."
        ])
def chatbot():
    print("Chatbot started. Type 'bye' to exit.")
    while True:
        user = input("You: ").strip()
        if not user:
            continue
        reply = get_reply(user)
        print("Bot:", reply)
        if any(w in user.lower().split() for w in ["bye", "exit", "quit", "goodbye"]):
            break
chatbot()