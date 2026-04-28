def get_bot_response(user_input):
    # Normalize input to lowercase to make it case-insensitive
    user_input = user_input.lower().strip()
    
    # Predefined rule-based responses
    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm doing great, thanks for asking! How are you?"
    elif "bye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "I'm sorry, I don't understand that. Could you try saying 'hello' or 'how are you'?"

def start_chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ")
        response = get_bot_response(user_input)
        print(f"Chatbot: {response}")
        
        # Break the loop if the user says goodbye
        if "bye" in user_input.lower():
            break

if __name__ == "__main__":
    start_chatbot()