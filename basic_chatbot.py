
# CodeAlpha Task 4: Basic Chatbot

def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Chatbot: Hi! How can I help you?")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input == "hello" or user_input == "hi":
            print("Chatbot: Hi!")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user_input == "what is your name":
            print("Chatbot: I am a Python chatbot.")

        elif user_input == "what can you do":
            print("Chatbot: I can answer simple questions.")

        elif user_input == "thank you":
            print("Chatbot: You're welcome!")

        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: Sorry, I don't understand.")

    print("\nChatbot session ended.")


chatbot()
