#!/usr/bin/env python3
"""
Test script for FeatureExtractor class
"""

from src.text_processor import TextProcessor
from src.feature_extractor import FeatureExtractor

def test_feature_extractor():
    """Test the FeatureExtractor functionality"""
    processor = TextProcessor()
    extractor = FeatureExtractor()
    
    # Sample documents
    documents = [
        "Data Scientist with Python machine learning experience",
        "Software Engineer skilled in Java JavaScript and React",
        "Python developer with Django Flask web development skills",
        "Machine learning engineer with TensorFlow PyTorch experience"
    ]
    
    print("Original documents:")
    for i, doc in enumerate(documents):
        print(f"{i+1}. {doc}")
    print("\n" + "="*60 + "\n")
    
    # Preprocess documents
    processed_docs = [processor.preprocess_text(doc) for doc in documents]
    print("Processed documents:")
    for i, doc in enumerate(processed_docs):
        print(f"{i+1}. {' '.join(doc)}")
    print("\n" + "="*60 + "\n")
    
    # Fit and transform
    feature_matrix = extractor.fit_transform(processed_docs)
    print(f"Feature matrix shape: {feature_matrix.shape}")
    print(f"Number of features: {len(extractor.get_feature_names())}")
    print("\n" + "="*60 + "\n")
    
    # Test similarity calculation
    similarity = extractor.calculate_similarity(
        feature_matrix[0:1], feature_matrix[2:3]  # Doc 1 vs Doc 3 (both Python)
    )
    print(f"Similarity between doc 1 and doc 3: {similarity:.3f}")
    
    similarity = extractor.calculate_similarity(
        feature_matrix[0:1], feature_matrix[1:2]  # Doc 1 vs Doc 2 (different)
    )
    print(f"Similarity between doc 1 and doc 2: {similarity:.3f}")
    print("\n" + "="*60 + "\n")
    
    # Test top features
    top_features = extractor.get_top_features(feature_matrix[0:1], top_k=5)
    print("Top features for document 1:")
    for feature, score in top_features:
        print(f"  {feature}: {score:.3f}")

if __name__ == "__main__":
    test_feature_extractor()