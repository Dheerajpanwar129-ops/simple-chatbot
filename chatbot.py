import random
import re

class SimpleChatbot:
    def __init__(self, name="Bot"):
        self.name = name
        self.rules = [
            (r'hi|hello|hey', ["Hello!", "Hi there!", "Hey! How can I help you?"]),
            (r'how are you', ["I'm doing great, thanks for asking!", "I'm just a program, but I'm functioning well!"]),
            (r'what is your name|who are you', [f"I'm {self.name}, your friendly chatbot!"]),
            (r'bye|goodbye|exit|quit', ["Goodbye! Have a great day!", "See you later!"]),
            (r'thank you|thanks', ["You're welcome!", "No problem!"]),
            (r'your age|how old are you', ["I don't have an age, I'm just code!"]),""
            (r'weather', ["I can't check the weather, but I hope it's nice where you are!"]),
            (r'(.*) your creator|who made you', ["I was created by a programmer using Python!"]),
            (r'help', ["I can chat about simple things. Try asking me about myself!"]),
        ]
        self.default_responses = [
            "I'm not sure I understand. Could you rephrase that?",
            "Interesting! Tell me more.",
            "Hmm, I don't have an answer for that yet.",
            "Can you elaborate on that?"
        ]

    def respond(self, user_input):
        user_input = user_input.lower().strip()

        # Check exit condition
        if re.search(r'bye|goodbye|exit|quit', user_input):
            return random.choice([r for pattern, responses in self.rules 
                                   if pattern == r'bye|goodbye|exit|quit' 
                                   for r in responses]), True

        # Match against rules
        for pattern, responses in self.rules:
            if re.search(pattern, user_input):
                return random.choice(responses), False

        # Default response if no match found
        return random.choice(self.default_responses), False

    def start_chat(self):
        print(f"{self.name}: Hello! I'm {self.name}, your chatbot assistant. Type 'bye' to exit.\n")
        while True:
            user_input = input("You: ")
            response, should_exit = self.respond(user_input)
            print(f"{self.name}: {response}")
            if should_exit:
                break


if __name__ == "__main__":
    bot = SimpleChatbot(name="ChatBuddy")
    bot.start_chat()