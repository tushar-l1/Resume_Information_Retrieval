#!/usr/bin/env python3
"""
Test script for TextProcessor class
"""

from src.text_processor import TextProcessor

def test_text_processor():
    """Test the TextProcessor functionality"""
    processor = TextProcessor()
    
    # Test text
    sample_text = """
    John Doe is a Senior Data Scientist with 5 years of experience in Python, 
    Machine Learning, and SQL. He has worked with TensorFlow, scikit-learn, 
    and pandas for data analysis. Email: john.doe@email.com
    """
    
    print("Original text:")
    print(sample_text)
    print("\n" + "="*50 + "\n")
    
    # Test preprocessing
    processed_tokens = processor.preprocess_text(sample_text)
    print("Processed tokens:")
    print(processed_tokens)
    print(f"Number of tokens: {len(processed_tokens)}")
    print("\n" + "="*50 + "\n")
    
    # Test skill extraction
    skills = processor.extract_skills(sample_text)
    print("Extracted skills:")
    print(skills)
    print(f"Number of skills: {len(skills)}")
    print("\n" + "="*50 + "\n")
    
    # Test text cleaning
    cleaned_text = processor.clean_text(sample_text)
    print("Cleaned text:")
    print(cleaned_text)

if __name__ == "__main__":
    test_text_processor()