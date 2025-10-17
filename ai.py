# Import random module
import random

# Define greetings
greetings = ["Hello", "Hi", "Hey", "Greetings"]

# Define goodbyes
goodbyes = ["Bye", "Goodbye", "See you later", "Take care"]

# Define keywords and responses
keywords = ["How are you?", "What is your name?", "What do you like?","I love you"]
responses = ["I'm fine.", "My name is Chatbot.", "I like chatting with you.", "I love you too baby!"]

# Greet the user
print(random.choice(greetings))

# Start a loop
while True:
    # Get user input
    user_input = input("> ")
    # Check if user input is bye
    if user_input.lower() == "bye":
        # End the program with a goodbye
        print(random.choice(goodbyes))
        break
    # Check if user input matches any keyword
    elif user_input in keywords:
        # Respond with a matching response
        print(responses[keywords.index(user_input)])
    else:
        # Respond with a default message
        print("I don't understand.")