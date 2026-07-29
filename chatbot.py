import json
import random
import joblib

# Load model
model = joblib.load("model.pkl")

# Load intents
with open("intents.json", "r") as file:
    data = json.load(file)

print("Library Management Chatbot")
print("Type 'quit' to exit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Bot: Goodbye!")
        break

    tag = model.predict([user_input])[0]

    print("Predicted Tag:", tag)

    for intent in data["intents"]:
        if intent["tag"] == tag:
            response = random.choice(intent["responses"])
            print("Bot:", response)
            break