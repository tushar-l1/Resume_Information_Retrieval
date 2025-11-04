from typing import Dict, List, Optional
import uuid
from data.sample_jobs import SAMPLE_JOBS
from src.text_processor import TextProcessor

class JobManager:
    
    def __init__(self):
        self.jobs = {}
        self.text_processor = TextProcessor()
        self.processed_jobs = {}
    
    def load_sample_jobs(self) -> None:
        print("Loading sample job postings...")
        
        for job_data in SAMPLE_JOBS:
            self.add_job_from_data(job_data)
        
        print(f"Loaded {len(self.jobs)} sample job postings")
    
    def add_job_from_data(self, job_data: Dict) -> str:
        job_id = job_data["id"]
        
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
        
        processed_text = self.text_processor.preprocess_text(job_data["description"])
        self.processed_jobs[job_id] = processed_text
        
        return job_id
    
    def add_job(self, title: str, company: str, description: str) -> str:
        job_id = f"job_{str(uuid.uuid4())[:8]}"
        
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
        
        processed_text = self.text_processor.preprocess_text(description)
        self.processed_jobs[job_id] = processed_text
        
        return job_id
    
    def get_job(self, job_id: str) -> Optional[Dict]:
        return self.jobs.get(job_id)
    
    def get_all_jobs(self) -> List[Dict]:
        return list(self.jobs.values())
    
    def get_processed_jobs(self) -> Dict[str, List[str]]:
        return self.processed_jobs
    
    def get_job_count(self) -> int:
        return len(self.jobs)
    
    def get_jobs_by_title_keywords(self, keywords: List[str]) -> List[Dict]:
        matching_jobs = []
        keywords_lower = [kw.lower() for kw in keywords]
        
        for job in self.jobs.values():
            title_lower = job["title"].lower()
            if any(keyword in title_lower for keyword in keywords_lower):
                matching_jobs.append(job)
        
        return matching_jobs
