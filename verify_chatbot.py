from chatbot import FAQChatbot

def run_tests():
    """
    Runs a series of test cases to verify the performance and matching
    capabilities of the FAQChatbot.
    """
    chatbot = FAQChatbot()
    
    test_cases = [
        {
            "query": "Where can I find the final exam schedule?",
            "description": "Exact match query",
        },
        {
            "query": "how do I change my portal code?",
            "description": "Synonym match (using 'change' instead of 'reset', 'code' instead of 'password')",
        },
        {
            "query": "Is there a library fee?",
            "description": "Keyword conflict test (contains 'library' and 'fee', which are in different FAQs)",
        },
        {
            "query": "Can I get some food in the campus cafeteria?",
            "description": "Out-of-scope query (should trigger fallback response)",
        }
    ]
    
    print("==================================================")
    print("Running FAQ Chatbot Matching Verification Suite...")
    print("==================================================\n")
    
    for i, test in enumerate(test_cases, start=1):
        print(f"Test #{i}: {test['description']}")
        print(f"  User Query: '{test['query']}'")
        
        # The get_response method automatically prints the debug line showing the score
        response = chatbot.get_response(test['query'])
        print(f"  Response  : {response}")
        print("-" * 50)

if __name__ == "__main__":
    run_tests()
