import json
import os
from preprocess import clean_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQChatbot:
    """
    An FAQ Chatbot that matches user questions to a pre-defined set of FAQs
    using NLP preprocessing, TF-IDF representation, and Cosine Similarity.
    """
    
    def __init__(self, faq_file_path="faqs.json"):
        """
        Initializes the chatbot, loads the FAQ dataset, and trains the TF-IDF vectorizer.
        
        Args:
            faq_file_path (str): The file path to the JSON FAQ database.
        """
        self.faq_file_path = faq_file_path
        self.faqs = []
        
        # We initialize the TfidfVectorizer which will turn text into numerical representation.
        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = None
        
        # Load and prepare our data
        self._load_faqs()
        self._train_vectorizer()
        
    def _load_faqs(self):
        """Loads the FAQ dataset from the JSON file."""
        if not os.path.exists(self.faq_file_path):
            raise FileNotFoundError(f"FAQ database file not found at: {self.faq_file_path}")
            
        with open(self.faq_file_path, "r", encoding="utf-8") as file:
            self.faqs = json.load(file)
            
    def _train_vectorizer(self):
        """Preprocesses FAQ questions and builds the TF-IDF vector representation."""
        # 1. Extract the raw questions from the FAQ dataset
        questions = [faq["question"] for faq in self.faqs]
        
        # 2. Clean each question using our custom clean_text function
        preprocessed_questions = [clean_text(q) for q in questions]
        
        # 3. Fit the vectorizer on the preprocessed questions and transform them.
        # 'fit' learns the vocabulary (all unique words).
        # 'transform' calculates the TF-IDF scores and creates the numerical matrices (vectors).
        self.faq_vectors = self.vectorizer.fit_transform(preprocessed_questions)
        
    def get_response(self, user_query: str, threshold: float = 0.3) -> str:
        """
        Takes a user's question, compares it against the FAQ dataset, 
        and returns the most similar answer if it exceeds the similarity threshold.
        
        Args:
            user_query (str): The query typed by the user.
            threshold (float): The minimum similarity score required to return an answer.
            
        Returns:
            str: The matching answer, or a fallback response.
        """
        # 1. Preprocess the user's input question using the same cleaning rules
        cleaned_query = clean_text(user_query)
        
        # If the query is empty after preprocessing (e.g. only contains punctuation or stopwords)
        if not cleaned_query:
            return "I'm sorry, I couldn't understand that. Could you please ask in a different way?"
            
        # 2. Convert the preprocessed query into a TF-IDF vector.
        # We use transform() instead of fit_transform() here because we want to use 
        # the same vocabulary/weights that were learned during initialization.
        query_vector = self.vectorizer.transform([cleaned_query])
        
        # 3. Calculate cosine similarity between the user's query vector and all FAQ vectors.
        # cosine_similarity returns a 2D array of shape (1, number_of_faqs). 
        # We extract the first row [0] to get a flat 1D array of scores.
        similarities = cosine_similarity(query_vector, self.faq_vectors)[0]
        
        # 4. Find the index of the highest similarity score in the array
        best_match_idx = similarities.argmax()
        highest_similarity = similarities[best_match_idx]
        
        # For debugging/learning: print the similarity score to the console
        print(f"\n[DEBUG] Cleaned Query: '{cleaned_query}' | Match Score: {highest_similarity:.4f}")
        
        # 5. Check if the highest score passes our quality threshold
        if highest_similarity >= threshold:
            return self.faqs[best_match_idx]["answer"]
        else:
            return "I'm sorry, I don't have the answer to that question. Please contact the Student Support Desk at support@college.edu."


# Simple self-test when running this script directly
if __name__ == "__main__":
    chatbot = FAQChatbot()
    
    # Test 1: Close Match
    query_1 = "I forgot my password, how can I change it?"
    print(f"User: {query_1}")
    print(f"Bot:  {chatbot.get_response(query_1)}")
    
    # Test 2: Fallback (Unrelated)
    query_2 = "What are we having for lunch today?"
    print(f"\nUser: {query_2}")
    print(f"Bot:  {chatbot.get_response(query_2)}")
