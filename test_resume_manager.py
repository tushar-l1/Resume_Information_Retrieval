#!/usr/bin/env python3
"""
Test script for ResumeManager class with Kaggle data
"""

from src.resume_manager import ResumeManager

def test_resume_manager():
    """Test the ResumeManager functionality"""
    manager = ResumeManager()
    
    print("Testing ResumeManager with Kaggle structured data...")
    print("="*60)
    
    # Load data
    manager.load_data()
    
    print(f"\nTotal resumes loaded: {manager.get_resume_count()}")
    print("="*60)
    
    # Show first few resumes
    resumes = manager.get_all_resumes()
    for i, resume in enumerate(resumes[:3]):
        print(f"\nResume {i+1} (ID: {resume['id']}):")
        print(f"Category: {resume['category']}")
        print(f"Word count: {resume['metadata']['word_count']}")
        print(f"Skills found: {len(resume['skills'])}")
        print(f"Top skills: {resume['skills'][:5]}")
        print(f"Resume text preview:")
        print(resume['original_text'][:300] + "...")
        print("-" * 40)

if __name__ == "__main__":
    test_resume_manager()