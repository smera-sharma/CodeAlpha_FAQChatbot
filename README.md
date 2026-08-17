# CodeAlpha FAQ Chatbot
**CodeAlpha AI Internship Project**

A professional, beginner-friendly FAQ Chatbot built using Python and Natural Language Processing (NLP). This chatbot uses text preprocessing, TF-IDF (Term Frequency-Inverse Document Frequency) vectorization, and Cosine Similarity to find and return the best answers from a pre-defined FAQ dataset, bypassing rigid `if-else` rules.

---

## Project Objective
The goal of this project is to build an interactive, console-based FAQ Chatbot for a fictional **College Student Help Desk**. Rather than relying on exact keyword matches, the system processes raw text inputs dynamically, scores how closely a user's question aligns with our database questions, and returns appropriate answers (or a polite fallback response when queries are out-of-scope).

---

## How the Chatbot Works
The chatbot routes inputs through a pipeline of standard NLP and mathematical techniques:

1. **FAQ Dataset**: A structured JSON file (`faqs.json`) holds 20 questions and answers covering college-related queries (registration, exams, hostel, etc.).
2. **Text Preprocessing**: 
   - Converts user input and dataset questions to lowercase.
   - Strips away punctuation marks (replacing them with spaces to prevent word gluing).
   - Tokenizes the sentences into individual words.
3. **Stopword Removal**: Removes high-frequency, low-information words (e.g., *the, is, at, get, campus, want*) using a custom set to prevent false matching.
4. **Stemming**: Uses NLTK's `PorterStemmer` to reduce words to their base linguistic root (e.g., *fees* -> *fee*, *changing* -> *chang*), aligning word variants.
5. **TF-IDF Vectorization**: Converts the preprocessed words into numerical vectors where unique, highly-informative words are given higher statistical weights.
6. **Cosine Similarity**: Computes the angle between the user's query vector and all FAQ vectors to score relevance from `0.0` (no overlap) to `1.0` (exact overlap).
7. **Similarity Threshold**: Evaluates the highest similarity score. If it is greater than or equal to `0.3`, it returns the matching answer.
8. **Response / Fallback**: If the score falls below the threshold, it triggers a friendly, default fallback message directing the student to the help desk.

---

## Features
- **NLP-Based Matching**: Matches questions based on keywords and word roots, ignoring case, spacing, and punctuation.
- **Stemming Support**: Correctly matches singular/plural forms and verb tense variations.
- **Dynamic Thresholding**: Prevents incorrect matches on unrelated topics by using a quality-checking threshold.
- **Clean Structure**: Fully modular, separated code logic, making it easy to read and expand.
- **Self-Test Suites**: Offline testing and CLI client tools to verify system precision.

---

## Technologies
- **Python**: Core programming language.
- **NLTK (Natural Language Toolkit)**: Employed for its algorithmic `PorterStemmer`.
- **scikit-learn**: Used for `TfidfVectorizer` and `cosine_similarity` computations.

---

## Project Structure
```text
CodeAlpha_FAQChatbot/
│
├── faqs.json              # Fictional college student help desk FAQ database
├── preprocess.py          # NLP tokenization, stopword cleaning, and word stemming
├── chatbot.py             # Match engine using TF-IDF and Cosine Similarity
├── main.py                # Command-line interface for interactive chatting
├── verify_chatbot.py      # Script to automatically test and evaluate match accuracy
└── requirements.txt       # Project package dependencies
```

---

## Installation
1. Clone or navigate to the project directory.
2. Install dependencies using pip:
   ```bash
   python -m pip install -r requirements.txt
   ```

---

## Usage

### Running the Chatbot
Start the interactive chatbot session in the console:
```bash
python main.py
```
Type `exit`, `quit`, or `bye` to terminate the session.

### Running Verification Tests
Execute the offline test suite to view token cleaning results and similarity match scores:
```bash
python verify_chatbot.py
```

---

## Example Conversations & Test Results

### 1. Exact Match
- **User Query**: *"Where can I find the final exam schedule?"*
- **Cleaned Query**: `find final exam schedul` (Match Score: `1.0000`)
- **Chatbot Response**: *"The final exam schedule is published on the college website under the 'Academics' section..."*

### 2. Differently Worded Query
- **User Query**: *"how do I change my portal code?"*
- **Cleaned Query**: `chang portal code` (Match Score: `0.5774`)
- **Chatbot Response**: *"Click the 'Forgot Password' link on the portal login page..."* *(Successfully matched 'change' to 'reset' and 'code' to 'password' via context).*

### 3. Word Root matching (Fee vs Fees)
- **User Query**: *"Is there a library fee?"*
- **Cleaned Query**: `librari fee` (Match Score: `0.4336`)
- **Chatbot Response**: *"Tuition fees can be paid online via the Student Portal under the 'Finance' tab..."* *(Matched 'fee' to 'fees' through stemming).*

### 4. Out-of-Scope Fallback
- **User Query**: *"Can I get food in the cafeteria?"*
- **Cleaned Query**: `food cafeteria` (Match Score: `0.0000`)
- **Chatbot Response**: *"I'm sorry, I don't have the answer to that question. Please contact the Student Support Desk at support@college.edu."*

---

## Limitations
- **JSON Knowledge Bound**: The chatbot only knows answers defined in `faqs.json`. It cannot answer general knowledge or external queries.
- **Not Generative**: The chatbot does not write new sentences. It only retrieves pre-written answers.
- **No Semantic/Context Understanding**: TF-IDF only tracks exact words and stems. It does not recognize abstract synonyms unless they share the same word roots (e.g., if the database uses "faculty" and the user says "teachers", it will fail to match unless those synonyms are manually handled or mapped).

---

## Future Improvements
- **Semantic Word Embeddings**: Integrate pre-trained word vectors (like Word2Vec, GloVe, or Sentence-Transformers) to recognize abstract synonyms (e.g., *instructor* matching *professor*).
- **Expanded FAQ Dataset**: Grow the database size to handle a wider set of campus student support queries.
- **GUI or Web Interface**: Build a web-based dashboard using Flask, FastAPI, or Streamlit.
- **Multilingual Support**: Implement translation or multi-language vector training.
