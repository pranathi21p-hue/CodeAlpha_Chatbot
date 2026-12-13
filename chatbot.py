def get_reply(message):
    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I am CodeBot."
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."


print("Chatbot started. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower().strip()
    print("Bot:", get_reply(user_input))

    if user_input == "bye":
        break
