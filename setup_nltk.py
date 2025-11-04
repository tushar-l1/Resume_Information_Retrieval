#!/usr/bin/env python3

import nltk
import ssl

def setup_nltk():
    try:
        try:
            _create_unverified_https_context = ssl._create_unverified_context
        except AttributeError:
            pass
        else:
            ssl._create_default_https_context = _create_unverified_https_context
        
        print("Downloading NLTK data...")
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('wordnet', quiet=True)
        print("NLTK data downloaded successfully!")
        
    except Exception as e:
        print(f"Error downloading NLTK data: {e}")
        print("Please ensure you have internet connection and try again.")

if __name__ == "__main__":
    setup_nltk()
