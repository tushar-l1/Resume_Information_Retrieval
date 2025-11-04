#!/usr/bin/env python3

from src.job_manager import JobManager

def test_job_manager():
    manager = JobManager()
    
    print("Testing JobManager...")
    print("="*60)
    
    manager.load_sample_jobs()
    
    print(f"\nTotal job postings loaded: {manager.get_job_count()}")
    print("="*60)
    
    jobs = manager.get_all_jobs()
    for i, job in enumerate(jobs[:3]):
        print(f"\nJob {i+1} (ID: {job['id']}):")
        print(f"Title: {job['title']}")
        print(f"Company: {job['company']}")
        print(f"Word count: {job['metadata']['word_count']}")
        print(f"Required skills found: {len(job['required_skills'])}")
        print(f"Top skills: {job['required_skills'][:8]}")
        print(f"Description preview:")
        print(job['description'][:200] + "...")
        print("-" * 40)
    
    print(f"\nSearching for 'Database' jobs:")
    db_jobs = manager.get_jobs_by_title_keywords(['Database'])
    for job in db_jobs:
        print(f"- {job['title']} at {job['company']}")

if __name__ == "__main__":
    test_job_manager()
