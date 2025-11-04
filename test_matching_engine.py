"""
Test script for MatchingEngine functionality
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.matching_engine import MatchingEngine
from src.resume_manager import ResumeManager
from src.job_manager import JobManager

def test_matching_engine():
    """Test the MatchingEngine functionality"""
    print("Testing MatchingEngine...")
    
    # Initialize managers
    resume_manager = ResumeManager()
    job_manager = JobManager()
    
    # Load sample data
    resume_manager.load_sample_data()
    job_manager.load_sample_jobs()
    
    print(f"Loaded {resume_manager.get_resume_count()} resumes")
    print(f"Loaded {job_manager.get_job_count()} jobs")
    
    # Initialize matching engine
    matching_engine = MatchingEngine(resume_manager, job_manager)
    
    # Test fitting
    matching_engine.fit_all_documents()
    
    # Get statistics
    stats = matching_engine.get_statistics()
    print(f"Matching engine statistics: {stats}")
    
    # Test finding matches for first resume
    resumes = resume_manager.get_all_resumes()
    if resumes:
        test_resume = resumes[0]
        print(f"\nTesting matches for resume: {test_resume['id']} ({test_resume['category']})")
        
        matches = matching_engine.find_matches(test_resume['id'], top_k=3)
        
        print(f"Found {len(matches)} matches:")
        for i, match in enumerate(matches, 1):
            print(f"{i}. {match['job_title']} at {match['company']}")
            print(f"   Similarity: {match['similarity_percentage']}")
            print(f"   Keywords: {', '.join(match['matching_keywords'][:5])}")
            print(f"   {match['explanation']}")
            print()
        
        # Test detailed explanation
        if matches:
            best_match = matches[0]
            explanation = matching_engine.explain_match(test_resume['id'], best_match['job_id'])
            print("Detailed explanation for best match:")
            print(f"Job: {explanation['job_title']} at {explanation['company']}")
            print(f"Similarity: {explanation['similarity_percentage']}")
            print(f"Skill overlap: {explanation['skill_overlap']}")
            print(f"Recommendation: {explanation['recommendation']}")
    
    print("\nMatchingEngine test completed successfully!")

if __name__ == "__main__":
    test_matching_engine()