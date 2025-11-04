from typing import Dict, List, Tuple, Optional
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from src.feature_extractor import FeatureExtractor
from src.resume_manager import ResumeManager
from src.job_manager import JobManager

class MatchingEngine:
    
    def __init__(self, resume_manager: ResumeManager, job_manager: JobManager):
        self.resume_manager = resume_manager
        self.job_manager = job_manager
        self.feature_extractor = FeatureExtractor()
        self.is_fitted = False
        self.resume_vectors = None
        self.job_vectors = None
        self.all_documents = []
        self.resume_ids = []
        self.job_ids = []
    
    def fit_all_documents(self) -> None:
        # Create unified vocabulary for consistent similarity calculations
        print("Fitting feature extractor on all documents...")
        
        # Get all processed texts
        processed_resumes = self.resume_manager.get_processed_resumes()
        processed_jobs = self.job_manager.get_processed_jobs()
        
        # Combine all documents for vocabulary building
        self.all_documents = []
        self.resume_ids = []
        self.job_ids = []
        
        # Add resume documents
        for resume_id, processed_text in processed_resumes.items():
            self.all_documents.append(" ".join(processed_text))
            self.resume_ids.append(resume_id)
        
        # Add job documents
        for job_id, processed_text in processed_jobs.items():
            self.all_documents.append(" ".join(processed_text))
            self.job_ids.append(job_id)
        
        if not self.all_documents:
            raise ValueError("No documents found to fit. Please add resumes and jobs first.")
        
        # Fit and transform all documents
        all_vectors = self.feature_extractor.fit_transform(self.all_documents)
        
        # Split vectors back into resumes and jobs
        num_resumes = len(self.resume_ids)
        self.resume_vectors = all_vectors[:num_resumes]
        self.job_vectors = all_vectors[num_resumes:]
        
        self.is_fitted = True
        print(f"Feature extractor fitted on {len(self.all_documents)} documents")
        print(f"Vocabulary size: {len(self.feature_extractor.get_feature_names())}")
    
    def find_matches(self, resume_id: str, top_k: int = 5) -> List[Dict]:
        """
        Find the best job matches for a given resume
        
        Args:
            resume_id: ID of the resume to match
            top_k: Number of top matches to return
            
        Returns:
            List of match dictionaries sorted by similarity score
        """
        if not self.is_fitted:
            self.fit_all_documents()
        
        # Find resume index
        try:
            resume_index = self.resume_ids.index(resume_id)
        except ValueError:
            raise ValueError(f"Resume ID '{resume_id}' not found")
        
        if self.job_vectors.shape[0] == 0:
            return []
        
        # Get resume vector
        resume_vector = self.resume_vectors[resume_index]
        
        # Calculate similarities with all jobs
        similarities = cosine_similarity(resume_vector, self.job_vectors).flatten()
        
        # Get top matches
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        matches = []
        for idx in top_indices:
            job_id = self.job_ids[idx]
            job = self.job_manager.get_job(job_id)
            similarity_score = similarities[idx]
            
            if similarity_score > 0:  # Only include positive similarities
                match_info = {
                    "job_id": job_id,
                    "job_title": job["title"],
                    "company": job["company"],
                    "similarity_score": float(similarity_score),
                    "similarity_percentage": f"{similarity_score * 100:.1f}%",
                    "matching_keywords": self._find_matching_keywords(resume_id, job_id),
                    "explanation": self._generate_explanation(similarity_score, resume_id, job_id)
                }
                matches.append(match_info)
        
        return matches
    
    def calculate_similarity(self, resume_id: str, job_id: str) -> float:
        """
        Calculate similarity between a specific resume and job
        
        Args:
            resume_id: ID of the resume
            job_id: ID of the job
            
        Returns:
            Cosine similarity score (0-1)
        """
        if not self.is_fitted:
            self.fit_all_documents()
        
        try:
            resume_index = self.resume_ids.index(resume_id)
            job_index = self.job_ids.index(job_id)
        except ValueError as e:
            raise ValueError(f"ID not found: {e}")
        
        resume_vector = self.resume_vectors[resume_index]
        job_vector = self.job_vectors[job_index]
        
        similarity = cosine_similarity(resume_vector, job_vector)[0][0]
        return float(similarity)
    
    def explain_match(self, resume_id: str, job_id: str) -> Dict:
        """
        Provide detailed explanation of why a resume matches a job
        
        Args:
            resume_id: ID of the resume
            job_id: ID of the job
            
        Returns:
            Dictionary with detailed match explanation
        """
        similarity_score = self.calculate_similarity(resume_id, job_id)
        matching_keywords = self._find_matching_keywords(resume_id, job_id)
        
        resume = self.resume_manager.get_resume(resume_id)
        job = self.job_manager.get_job(job_id)
        
        explanation = {
            "resume_id": resume_id,
            "job_id": job_id,
            "job_title": job["title"],
            "company": job["company"],
            "similarity_score": similarity_score,
            "similarity_percentage": f"{similarity_score * 100:.1f}%",
            "matching_keywords": matching_keywords,
            "resume_skills": resume["skills"],
            "job_skills": job["required_skills"],
            "skill_overlap": list(set(resume["skills"]) & set(job["required_skills"])),
            "explanation": self._generate_explanation(similarity_score, resume_id, job_id),
            "recommendation": self._generate_recommendation(similarity_score, resume_id, job_id)
        }
        
        return explanation
    
    def _find_matching_keywords(self, resume_id: str, job_id: str) -> List[str]:
        """
        Find common keywords between resume and job based on TF-IDF features
        
        Args:
            resume_id: ID of the resume
            job_id: ID of the job
            
        Returns:
            List of matching keywords
        """
        try:
            resume_index = self.resume_ids.index(resume_id)
            job_index = self.job_ids.index(job_id)
        except ValueError:
            return []
        
        # Get feature vectors
        resume_vector = self.resume_vectors[resume_index].toarray().flatten()
        job_vector = self.job_vectors[job_index].toarray().flatten()
        
        # Get feature names
        feature_names = self.feature_extractor.get_feature_names()
        
        # Find features that are present in both documents
        matching_keywords = []
        for i, (resume_score, job_score) in enumerate(zip(resume_vector, job_vector)):
            if resume_score > 0 and job_score > 0:  # Both have this feature
                # Weight by the minimum score to prioritize strong matches
                importance = min(resume_score, job_score)
                matching_keywords.append((feature_names[i], importance))
        
        # Sort by importance and return top keywords
        matching_keywords.sort(key=lambda x: x[1], reverse=True)
        return [keyword for keyword, _ in matching_keywords[:10]]
    
    def _generate_explanation(self, similarity_score: float, resume_id: str, job_id: str) -> str:
        """Generate human-readable explanation for the match"""
        if similarity_score >= 0.7:
            return "Excellent match with strong alignment in skills and experience"
        elif similarity_score >= 0.5:
            return "Good match with solid overlap in key requirements"
        elif similarity_score >= 0.3:
            return "Moderate match with some relevant skills and experience"
        elif similarity_score >= 0.1:
            return "Limited match with minimal overlap in requirements"
        else:
            return "Poor match with little alignment in skills or experience"
    
    def _generate_recommendation(self, similarity_score: float, resume_id: str, job_id: str) -> str:
        """Generate recommendation based on match quality"""
        resume = self.resume_manager.get_resume(resume_id)
        job = self.job_manager.get_job(job_id)
        
        if similarity_score >= 0.5:
            return "Strong candidate - recommend applying"
        elif similarity_score >= 0.3:
            return "Consider applying after highlighting relevant experience"
        else:
            # Find missing skills
            resume_skills = set(resume["skills"])
            job_skills = set(job["required_skills"])
            missing_skills = job_skills - resume_skills
            
            if missing_skills:
                missing_list = ", ".join(list(missing_skills)[:3])
                return f"Consider developing skills in: {missing_list}"
            else:
                return "Focus on better highlighting relevant experience in application"
    
    def get_statistics(self) -> Dict:
        """Get matching engine statistics"""
        if not self.is_fitted:
            return {"status": "not_fitted"}
        
        return {
            "status": "fitted",
            "total_resumes": len(self.resume_ids),
            "total_jobs": len(self.job_ids),
            "vocabulary_size": len(self.feature_extractor.get_feature_names()),
            "total_documents": len(self.all_documents)
        }