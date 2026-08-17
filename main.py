import sys
from chatbot import FAQChatbot

def main():
    print("==================================================")
    print("Welcome to the College Student Help Desk Chatbot!")
    print("Ask me anything about registration, portal passwords,")
    print("library rules, timetables, and campus facilities.")
    print("Type 'exit', 'quit', or 'bye' to end the chat.")
    print("==================================================")
    
    # Initialize the FAQ Chatbot
    try:
        # The chatbot class loads the JSON data, preprocesses it,
        # and trains the TF-IDF vectorizer ready for matching queries.
        chatbot = FAQChatbot(faq_file_path="faqs.json")
    except Exception as e:
        print(f"Error loading the FAQ database: {e}")
        sys.exit(1)
        
    print("\nChatbot: Hello! How can I help you today?")
    
    # Run the interactive console loop
    while True:
        try:
            # 1. Capture user input
            user_input = input("\nYou: ").strip()
            
            # 2. Check if the user wants to leave
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("Chatbot: Goodbye! Have a great day.")
                break
                
            # 3. Handle empty inputs gracefully
            if not user_input:
                continue
                
            # 4. Get response from the chatbot engine
            response = chatbot.get_response(user_input)
            
            # 5. Output the response
            print(f"Chatbot: {response}")
            
        except (KeyboardInterrupt, EOFError):
            # Handle Ctrl+C or Ctrl+D cleanly
            print("\nChatbot: Goodbye! Have a great day.")
            break

if __name__ == "__main__":
    main()
