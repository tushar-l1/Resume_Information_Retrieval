from typing import List
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

class TextProcessor:
    
    def __init__(self):
        self.stemmer = PorterStemmer()
        self.stop_words = set(stopwords.words('english'))
        
        # Keep technical skills for better resume-job matching
        self.technical_terms = {
            'python', 'java', 'sql', 'html', 'css', 'javascript', 'react', 
            'node', 'aws', 'docker', 'kubernetes', 'git', 'linux', 'windows',
            'machine learning', 'data science', 'ai', 'ml', 'nlp', 'deep learning'
        }
        
        self.stop_words = self.stop_words - self.technical_terms
    
    def preprocess_text(self, text: str) -> List[str]:
        cleaned_text = self.clean_text(text)
        
        # Tokenize
        tokens = word_tokenize(cleaned_text.lower())
        
        # Remove stop words and non-alphabetic tokens
        filtered_tokens = [
            token for token in tokens 
            if token.isalpha() and token not in self.stop_words and len(token) > 2
        ]
        
        # Stem tokens
        stemmed_tokens = [self.stemmer.stem(token) for token in filtered_tokens]
        
        return stemmed_tokens
    
    def clean_text(self, text: str) -> str:
        """
        Clean text by removing special characters and normalizing whitespace
        
        Args:
            text: Raw text to clean
            
        Returns:
            Cleaned text
        """
        # Remove email addresses and URLs
        text = re.sub(r'\S+@\S+', '', text)
        text = re.sub(r'http\S+|www\S+', '', text)
        
        # Remove special characters but keep spaces and basic punctuation
        text = re.sub(r'[^\w\s\-\.]', ' ', text)
        
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def extract_skills(self, text: str) -> List[str]:
        """
        Extract technical skills from text using predefined skill keywords
        
        Args:
            text: Text to extract skills from
            
        Returns:
            List of identified skills
        """
        # Comprehensive skill keywords
        skill_keywords = {
            # Programming Languages
            'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust',
            'swift', 'kotlin', 'scala', 'r', 'matlab', 'sql', 'html', 'css',
            
            # Frameworks and Libraries
            'react', 'angular', 'vue', 'node.js', 'express', 'django', 'flask', 'spring',
            'tensorflow', 'pytorch', 'scikit-learn', 'pandas', 'numpy', 'matplotlib',
            
            # Databases
            'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 'oracle',
            
            # Cloud and DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'linux',
            'windows', 'unix', 'bash', 'powershell',
            
            # Data Science and AI
            'machine learning', 'deep learning', 'data science', 'artificial intelligence',
            'nlp', 'computer vision', 'statistics', 'data analysis', 'big data',
            
            # Other Technical Skills
            'agile', 'scrum', 'rest api', 'microservices', 'testing', 'debugging'
        }
        
        text_lower = text.lower()
        found_skills = []
        
        for skill in skill_keywords:
            if skill in text_lower:
                found_skills.append(skill)
        
        return list(set(found_skills))  # Remove duplicates