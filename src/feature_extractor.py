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
            ngram_range=(1, 2),
            lowercase=True,
            stop_words='english'
        )
        self.is_fitted = False
        self.feature_matrix = None
    
    def fit_transform(self, documents: List[str]) -> csr_matrix:
        if isinstance(documents[0], list):
            documents = [' '.join(doc) for doc in documents]
        
        self.feature_matrix = self.vectorizer.fit_transform(documents)
        self.is_fitted = True
        return self.feature_matrix   
 
    def transform(self, documents: List[str]) -> csr_matrix:
        if not self.is_fitted:
            raise ValueError("FeatureExtractor must be fitted before transform")
        
        if isinstance(documents[0], list):
            documents = [' '.join(doc) for doc in documents]
        
        return self.vectorizer.transform(documents)
    
    def get_feature_names(self) -> List[str]:
        if not self.is_fitted:
            raise ValueError("FeatureExtractor must be fitted before getting feature names")
        
        return self.vectorizer.get_feature_names_out().tolist()
    
    def calculate_similarity(self, vector1: csr_matrix, 
                           vector2: csr_matrix) -> float:
        similarity = cosine_similarity(vector1, vector2)[0][0]
        return float(similarity)
    
    def calculate_similarity_matrix(self, vectors1: csr_matrix, 
                                  vectors2: csr_matrix) -> np.ndarray:
        return cosine_similarity(vectors1, vectors2)
    
    def get_top_features(self, vector: csr_matrix, top_k: int = 10) -> List[Tuple[str, float]]:
        if not self.is_fitted:
            raise ValueError("FeatureExtractor must be fitted before getting top features")
        
        feature_names = self.get_feature_names()
        vector_array = vector.toarray()[0]
        
        top_indices = np.argsort(vector_array)[-top_k:][::-1]
        
        top_features = [
            (feature_names[idx], vector_array[idx]) 
            for idx in top_indices if vector_array[idx] > 0
        ]
        
        return top_features
