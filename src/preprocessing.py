# src/preprocessing.py

# NOTE: Make sure NLTK data is downloaded once:
# import nltk
# nltk.download('punkt')
# nltk.download('punkt_tab')
# nltk.download('stopwords')

"""
Text Cleaning and Preprocessing Module
- Removes punctuation, numbers, URLs
- Converts to lowercase
- Removes stopwords
- Returns clean text ready for analysis
"""

import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import os

# Download required NLTK resources (only first time)
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

def clean_text(text: str) -> str:
    """Clean and preprocess raw resume text."""
    if not text:
        return ""

    # Convert to lowercase
    text = text.lower()

    # Remove URLs and emails
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)
    text = re.sub(r"\S+@\S+", "", text)

    # Remove punctuation, numbers, and special characters
    text = re.sub(r"[^a-z\s]", " ", text)

    # Tokenize and remove stopwords
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words("english"))
    tokens = [word for word in tokens if word not in stop_words and len(word) > 2]

    # Join cleaned tokens back to string
    return " ".join(tokens)
