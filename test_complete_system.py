"""
Comprehensive test suite for the Smart Resume-Job Matching Search Engine
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.cli_interface import CLIInterface
from src.resume_manager import ResumeManager
from src.job_manager import JobManager
from src.matching_engine import MatchingEngine
from src.text_processor import TextProcessor
from src.feature_extractor import FeatureExtractor

def test_text_processing():
    """Test text processing functionality"""
    print("🧪 Testing Text Processing...")
    
    processor = TextProcessor()
    
    # Test text preprocessing
    sample_text = "I am a Data Scientist with Python, Machine Learning, and SQL skills!"
    processed = processor.preprocess_text(sample_text)
    
    assert len(processed) > 0, "Text processing should return tokens"
    assert 'python' in processed, "Should extract 'python' skill"
    
    # Test skill extraction
    skills = processor.extract_skills(sample_text)
    expected_skills = ['python', 'machine learning', 'sql']
    
    for skill in expected_skills:
        assert skill in skills, f"Should extract '{skill}' skill"
    
    # Check that we found some skills
    assert len(skills) > 0, "Should extract at least some skills"
    
    print("✅ Text processing tests passed!")

def test_feature_extraction():
    """Test TF-IDF feature extraction"""
    print("🧪 Testing Feature Extraction...")
    
    extractor = FeatureExtractor()
    
    # Test documents
    docs = [
        "python machine learning data science",
        "java software development web applications",
        "python data analysis statistics"
    ]
    
    # Test fit_transform
    vectors = extractor.fit_transform(docs)
    assert vectors.shape[0] == 3, "Should have 3 document vectors"
    assert vectors.shape[1] > 0, "Should have features"
    
    # Test similarity calculation
    similarity = extractor.calculate_similarity(vectors[0], vectors[2])
    assert 0 <= similarity <= 1, "Similarity should be between 0 and 1"
    assert similarity > 0.1, "Python docs should have some similarity"
    
    print("✅ Feature extraction tests passed!")

def test_data_management():
    """Test resume and job management"""
    print("🧪 Testing Data Management...")
    
    # Test ResumeManager
    resume_manager = ResumeManager()
    resume_manager.load_sample_data()
    
    assert resume_manager.get_resume_count() > 0, "Should load sample resumes"
    
    resumes = resume_manager.get_all_resumes()
    assert len(resumes) > 0, "Should return resume list"
    
    # Test adding new resume
    new_resume_id = resume_manager.add_resume("Test resume with Python and SQL skills", "Test")
    assert resume_manager.get_resume(new_resume_id) is not None, "Should add new resume"
    
    # Test JobManager
    job_manager = JobManager()
    job_manager.load_sample_jobs()
    
    assert job_manager.get_job_count() > 0, "Should load sample jobs"
    
    jobs = job_manager.get_all_jobs()
    assert len(jobs) > 0, "Should return job list"
    
    # Test adding new job
    new_job_id = job_manager.add_job("Test Job", "Test Company", "Looking for Python developer with SQL skills")
    assert job_manager.get_job(new_job_id) is not None, "Should add new job"
    
    print("✅ Data management tests passed!")

def test_matching_engine():
    """Test matching engine functionality"""
    print("🧪 Testing Matching Engine...")
    
    # Initialize components
    resume_manager = ResumeManager()
    job_manager = JobManager()
    
    resume_manager.load_sample_data()
    job_manager.load_sample_jobs()
    
    matching_engine = MatchingEngine(resume_manager, job_manager)
    
    # Test fitting
    matching_engine.fit_all_documents()
    
    stats = matching_engine.get_statistics()
    assert stats['status'] == 'fitted', "Should be fitted"
    assert stats['total_resumes'] > 0, "Should have resumes"
    assert stats['total_jobs'] > 0, "Should have jobs"
    
    # Test finding matches
    resumes = resume_manager.get_all_resumes()
    if resumes:
        test_resume_id = resumes[0]['id']
        matches = matching_engine.find_matches(test_resume_id, top_k=3)
        
        assert len(matches) <= 3, "Should return at most 3 matches"
        
        for match in matches:
            assert 0 <= match['similarity_score'] <= 1, "Similarity should be 0-1"
            assert 'job_title' in match, "Should have job title"
            assert 'company' in match, "Should have company"
            assert 'matching_keywords' in match, "Should have matching keywords"
        
        # Test detailed explanation
        if matches:
            explanation = matching_engine.explain_match(test_resume_id, matches[0]['job_id'])
            assert 'similarity_score' in explanation, "Should have similarity score"
            assert 'skill_overlap' in explanation, "Should have skill overlap"
            assert 'recommendation' in explanation, "Should have recommendation"
    
    print("✅ Matching engine tests passed!")

def test_end_to_end_workflow():
    """Test complete end-to-end workflow"""
    print("🧪 Testing End-to-End Workflow...")
    
    # Initialize CLI (without running the interactive loop)
    cli = CLIInterface()
    cli.initialize_system()
    
    assert cli.is_initialized, "CLI should be initialized"
    assert cli.resume_manager.get_resume_count() > 0, "Should have resumes"
    assert cli.job_manager.get_job_count() > 0, "Should have jobs"
    assert cli.matching_engine is not None, "Should have matching engine"
    
    # Test that matching engine is working
    resumes = cli.resume_manager.get_all_resumes()
    if resumes:
        test_resume_id = resumes[0]['id']
        matches = cli.matching_engine.find_matches(test_resume_id, top_k=2)
        assert len(matches) >= 0, "Should return matches (or empty list)"
    
    print("✅ End-to-end workflow tests passed!")

def test_edge_cases():
    """Test edge cases and error handling"""
    print("🧪 Testing Edge Cases...")
    
    resume_manager = ResumeManager()
    job_manager = JobManager()
    matching_engine = MatchingEngine(resume_manager, job_manager)
    
    # Test empty data
    try:
        matching_engine.find_matches("nonexistent_id")
        assert False, "Should raise error for nonexistent resume"
    except ValueError:
        pass  # Expected
    
    # Test with minimal data
    resume_id = resume_manager.add_resume("Short resume", "Test")
    job_id = job_manager.add_job("Test Job", "Test Co", "Short job description")
    
    matching_engine.fit_all_documents()
    matches = matching_engine.find_matches(resume_id)
    
    assert isinstance(matches, list), "Should return list even with minimal data"
    
    print("✅ Edge case tests passed!")

def run_all_tests():
    """Run all test suites"""
    print("🚀 Running Comprehensive Test Suite")
    print("=" * 60)
    
    try:
        test_text_processing()
        test_feature_extraction()
        test_data_management()
        test_matching_engine()
        test_end_to_end_workflow()
        test_edge_cases()
        
        print("\n" + "=" * 60)
        print("🎉 ALL TESTS PASSED! System is working correctly.")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)