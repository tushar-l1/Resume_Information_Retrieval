"""
Job management module for handling job posting data
"""

from typing import Dict, List, Optional
import uuid
from data.sample_jobs import SAMPLE_JOBS
from src.text_processor import TextProcessor

class JobManager:
    """Manages job posting data creation, processing, and storage"""
    
    def __init__(self):
        self.jobs = {}
        self.text_processor = TextProcessor()
        self.processed_jobs = {}
    
    def load_sample_jobs(self) -> None:
        """Load sample job posting data for demonstration"""
        print("Loading sample job postings...")
        
        for job_data in SAMPLE_JOBS:
            self.add_job_from_data(job_data)
        
        print(f"Loaded {len(self.jobs)} sample job postings")
    
    def add_job_from_data(self, job_data: Dict) -> str:
        """
        Add a job posting from structured data
        
        Args:
            job_data: Dictionary containing job information
            
        Returns:
            Job ID
        """
        job_id = job_data["id"]
        
        # Store original job posting
        self.jobs[job_id] = {
            "id": job_id,
            "title": job_data["title"],
            "company": job_data["company"],
            "description": job_data["description"].strip(),
            "required_skills": self.text_processor.extract_skills(job_data["description"]),
            "metadata": {
                "word_count": len(job_data["description"].split()),
                "title": job_data["title"],
                "company": job_data["company"]
            }
        }
        
        # Process text for feature extraction
        processed_text = self.text_processor.preprocess_text(job_data["description"])
        self.processed_jobs[job_id] = processed_text
        
        return job_id
    
    def add_job(self, title: str, company: str, description: str) -> str:
        """
        Add a new job posting from user input
        
        Args:
            title: Job title
            company: Company name
            description: Job description text
            
        Returns:
            Job ID
        """
        job_id = f"job_{str(uuid.uuid4())[:8]}"
        
        # Store original job posting
        self.jobs[job_id] = {
            "id": job_id,
            "title": title,
            "company": company,
            "description": description.strip(),
            "required_skills": self.text_processor.extract_skills(description),
            "metadata": {
                "word_count": len(description.split()),
                "title": title,
                "company": company
            }
        }
        
        # Process text for feature extraction
        processed_text = self.text_processor.preprocess_text(description)
        self.processed_jobs[job_id] = processed_text
        
        return job_id
    
    def get_job(self, job_id: str) -> Optional[Dict]:
        """Get job posting by ID"""
        return self.jobs.get(job_id)
    
    def get_all_jobs(self) -> List[Dict]:
        """Get all job postings"""
        return list(self.jobs.values())
    
    def get_processed_jobs(self) -> Dict[str, List[str]]:
        """Get all processed job description texts"""
        return self.processed_jobs
    
    def get_job_count(self) -> int:
        """Get total number of job postings"""
        return len(self.jobs)
    
    def get_jobs_by_title_keywords(self, keywords: List[str]) -> List[Dict]:
        """
        Get jobs that match title keywords
        
        Args:
            keywords: List of keywords to search for in job titles
            
        Returns:
            List of matching job postings
        """
        matching_jobs = []
        keywords_lower = [kw.lower() for kw in keywords]
        
        for job in self.jobs.values():
            title_lower = job["title"].lower()
            if any(keyword in title_lower for keyword in keywords_lower):
                matching_jobs.append(job)
        
        return matching_jobs