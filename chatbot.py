def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == "hello":
        return "Hi! 👋 I'm your assistant. How can i help?"
    
    elif user_input == "how are you":
        return "I'm doing great! How about You? 😊"

    elif user_input == "i'm cool dude":
        return "That sounds great! Buddy😎"
    
    elif user_input == "i need a help": 
        return "I will support you as long as i can do 😅"
    
    elif user_input == "bye":
        return "Goodbye!👋"
    
    else:
        return "I don't understand that 😓"

def chatbot():
    print("Bot: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ")
        
        response = get_response(user_input)
        print("Bot:", response)

        if user_input.lower().strip() == "bye":
            break

# Run chatbot
chatbot()