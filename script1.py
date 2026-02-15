import random
def chatbot():
    responses = {
 "hello": "Hi there! How can I help you? Viktotor7",
        "how are you": "I'm doing great, thanks for asking!",
        "what is your name": "I'm a simple chatbot! Make out of Python code.",
        "bye": "Goodbye! Have a great day!",
        "help": "I can chat with you. Try saying hello, asking how I am, or say bye to exit.",
    }

    print("chatbot: Hi! Type 'bye' to exit or 'help' for commands.\n")

while True:
    user_input = input("MrBeast: ").lower().strip()
    user_input = input("Y: ").lower().strip()

    if not user_input:
        continue
        if user_input == "bye":
            print ("Chatbot: Goodbye! Viktotor7")
            break

            if user_input in responses:
                print(f"Chatbot: {responses[user_input]}")
            else:
                matched= False
                for key in responses:
                    if key in user_input:
                        print(f"Chatbot: {responses[key]}")
                        matched = True
                        break

                        if not matched:
                            chatbot()
                            print("Chatbot: I didn't understand that. Type 'help' for available commands.")