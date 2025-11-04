from typing import List, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import csr_matrix

class FeatureExtractor:
    
    def __init__(self, max_features=1000, min_df=1, max_df=0.95):
        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            min_df=min_df,
            max_df=max_df,
            ngram_range=(1, 2),  # Use unigrams and bigrams for better matching
            lowercase=True,
            stop_words='english'
        )
        self.is_fitted = False
        self.feature_matrix = None
    
    def fit_transform(self, documents: List[str]) -> csr_matrix:
        """
        Fit the vectorizer and transform documents to TF-IDF vectors
        
        Args:
            documents: List of preprocessed text documents
            
        Returns:
            TF-IDF feature matrix
        """
        # Join tokens back to strings for TfidfVectorizer
        if isinstance(documents[0], list):
            documents = [' '.join(doc) for doc in documents]
        
        self.feature_matrix = self.vectorizer.fit_transform(documents)
        self.is_fitted = True
        return self.feature_matrix   
 
    def transform(self, documents: List[str]) -> csr_matrix:
        """
        Transform documents to TF-IDF vectors using fitted vectorizer
        
        Args:
            documents: List of preprocessed text documents
            
        Returns:
            TF-IDF feature matrix
        """
        if not self.is_fitted:
            raise ValueError("FeatureExtractor must be fitted before transform")
        
        # Join tokens back to strings for TfidfVectorizer
        if isinstance(documents[0], list):
            documents = [' '.join(doc) for doc in documents]
        
        return self.vectorizer.transform(documents)
    
    def get_feature_names(self) -> List[str]:
        """
        Get feature names from the fitted vectorizer
        
        Returns:
            List of feature names
        """
        if not self.is_fitted:
            raise ValueError("FeatureExtractor must be fitted before getting feature names")
        
        return self.vectorizer.get_feature_names_out().tolist()
    
    def calculate_similarity(self, vector1: csr_matrix, 
                           vector2: csr_matrix) -> float:
        """
        Calculate cosine similarity between two vectors
        
        Args:
            vector1: First TF-IDF vector
            vector2: Second TF-IDF vector
            
        Returns:
            Cosine similarity score (0-1)
        """
        similarity = cosine_similarity(vector1, vector2)[0][0]
        return float(similarity)
    
    def calculate_similarity_matrix(self, vectors1: csr_matrix, 
                                  vectors2: csr_matrix) -> np.ndarray:
        """
        Calculate cosine similarity matrix between two sets of vectors
        
        Args:
            vectors1: First set of TF-IDF vectors
            vectors2: Second set of TF-IDF vectors
            
        Returns:
            Similarity matrix
        """
        return cosine_similarity(vectors1, vectors2)
    
    def get_top_features(self, vector: csr_matrix, top_k: int = 10) -> List[Tuple[str, float]]:
        """
        Get top features from a TF-IDF vector
        
        Args:
            vector: TF-IDF vector
            top_k: Number of top features to return
            
        Returns:
            List of (feature_name, score) tuples
        """
        if not self.is_fitted:
            raise ValueError("FeatureExtractor must be fitted before getting top features")
        
        feature_names = self.get_feature_names()
        vector_array = vector.toarray()[0]
        
        # Get indices of top features
        top_indices = np.argsort(vector_array)[-top_k:][::-1]
        
        # Get feature names and scores
        top_features = [
            (feature_names[idx], vector_array[idx]) 
            for idx in top_indices if vector_array[idx] > 0
        ]
        
        return top_features