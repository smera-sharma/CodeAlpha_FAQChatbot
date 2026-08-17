import string
from nltk.stem import PorterStemmer

# A set of common English stopwords to filter out from user queries and FAQ questions.
# These words are highly frequent but contain very little semantic value for finding matches.
# Added low-information words: get, go, want, campus, can, could, would
STOPWORDS = {
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", 
    "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she", 
    "her", "hers", "herself", "it", "its", "itself", "they", "them", "their", 
    "theirs", "themselves", "what", "which", "who", "whom", "this", "that", 
    "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", 
    "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an", 
    "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", 
    "at", "by", "for", "with", "about", "against", "between", "into", "through", 
    "during", "before", "after", "above", "below", "to", "from", "up", "down", 
    "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", 
    "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", 
    "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", 
    "own", "same", "so", "than", "too", "very", "s", "t", "can", "will", "just", 
    "don", "should", "now", "get", "go", "want", "campus", "could", "would"
}

# Initialize the Porter Stemmer once at the module level
stemmer = PorterStemmer()

def clean_text(text: str) -> str:
    """
    Preprocesses raw text to extract key stemmed keywords.
    
    Processing steps:
    1. Converts text to lowercase.
    2. Removes punctuation characters (replacing them with spaces to keep words separated).
    3. Splits text into individual words.
    4. Removes common English stopwords.
    5. Stems the remaining words to their base form using PorterStemmer.
    6. Rejoins the stemmed words back into a single clean string.
    
    Args:
        text (str): The raw input string to clean.
        
    Returns:
        str: A space-separated string of cleaned, stemmed keywords.
    """
    # 1. Convert text to lowercase
    text_lower = text.lower()
    
    # 2. Remove punctuation
    # We replace punctuation with spaces to avoid accidentally gluing words together
    clean_chars = []
    for char in text_lower:
        if char in string.punctuation:
            clean_chars.append(" ")
        else:
            clean_chars.append(char)
    text_no_punc = "".join(clean_chars)
    
    # 3. Split text into individual words
    words = text_no_punc.split()
    
    # 4 & 5. Remove stopwords and apply stemming to the remaining words
    stemmed_words = []
    for word in words:
        if word not in STOPWORDS:
            stemmed_word = stemmer.stem(word)
            stemmed_words.append(stemmed_word)
            
    # 6. Rejoin the words back into a single clean string
    return " ".join(stemmed_words)


# Simple manual test when running this script directly
if __name__ == "__main__":
    test_input = "I forgot my password, how can I change it?"
    test_output = clean_text(test_input)
    print("Test Input: ", test_input)
    print("Test Output:", test_output)
    # Note: 'change' stems to 'chang' using PorterStemmer
    expected = "forgot password chang"
    assert test_output == expected, f"Expected '{expected}', got '{test_output}'"
    print("Self-test passed!")