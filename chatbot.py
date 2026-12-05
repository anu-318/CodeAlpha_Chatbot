def get_reply(message):
    message = message.lower().strip(" !?.")

    if message in ["hello", "hi", "hey"]:
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm PyBot."
    elif message == "help":
        return "Try: hello, how are you, what is your name, bye"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand. Type 'help'."


def chat():
    print("PyBot: Hello! Type 'bye' to exit.")
    while True:
        reply = get_reply(input("You: "))
        print("PyBot:", reply)
        if reply == "Goodbye!":
            break


if __name__ == "__main__":
    chat()
