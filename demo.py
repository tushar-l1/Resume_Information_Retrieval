#!/usr/bin/env python3
"""
Smart Resume-Job Matching Search Engine - Complete Demo
This script demonstrates all the key features of the system
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.cli_interface import CLIInterface
from src.resume_manager import ResumeManager
from src.job_manager import JobManager
from src.matching_engine import MatchingEngine

def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f"🎯 {title}")
    print("=" * 70)

def print_section(title):
    """Print a formatted section header"""
    print(f"\n📋 {title}")
    print("-" * 50)

def demo_system_initialization():
    """Demonstrate system initialization"""
    print_header("SMART RESUME-JOB MATCHING SEARCH ENGINE DEMO")
    
    print("🚀 Initializing the system...")
    
    # Initialize CLI
    cli = CLIInterface()
    cli.initialize_system()
    
    return cli

def demo_data_overview(cli):
    """Demonstrate data overview"""
    print_section("DATA OVERVIEW")
    
    resumes = cli.resume_manager.get_all_resumes()
    jobs = cli.job_manager.get_all_jobs()
    
    print(f"📄 Total Resumes: {len(resumes)}")
    print(f"💼 Total Job Postings: {len(jobs)}")
    
    # Show sample resumes
    print("\n📄 Sample Resumes:")
    for i, resume in enumerate(resumes[:5], 1):
        category = resume.get('metadata', {}).get('category', 'Professional')
        skills_preview = ', '.join(resume['skills'][:4])
        print(f"  {i}. [{category}] {resume['id']} - Skills: {skills_preview}...")
    
    # Show sample jobs
    print("\n💼 Sample Job Postings:")
    for i, job in enumerate(jobs, 1):
        skills_preview = ', '.join(job['required_skills'][:4])
        print(f"  {i}. {job['title']} at {job['company']}")
        print(f"     Skills: {skills_preview}...")

def demo_matching_functionality(cli):
    """Demonstrate the core matching functionality"""
    print_section("RESUME-JOB MATCHING DEMONSTRATION")
    
    resumes = cli.resume_manager.get_all_resumes()
    
    # Demo with different types of resumes
    demo_resumes = []
    
    # Find resumes with different characteristics
    for resume in resumes:
        skills = resume['skills']
        if any('python' in skill.lower() or 'data' in skill.lower() for skill in skills):
            demo_resumes.append(('Data Science Professional', resume))
            break
    
    for resume in resumes:
        skills = resume['skills']
        if any('java' in skill.lower() or 'software' in skill.lower() for skill in skills):
            demo_resumes.append(('Software Developer', resume))
            break
    
    # If we don't have specific types, just use first two
    if len(demo_resumes) < 2:
        demo_resumes = [('Professional', resumes[0]), ('Professional', resumes[1])]
    
    for profile_type, resume in demo_resumes[:2]:
        print(f"\n🔍 Finding matches for {profile_type} (ID: {resume['id']})")
        print(f"📋 Resume Skills: {', '.join(resume['skills'][:8])}")
        
        matches = cli.matching_engine.find_matches(resume['id'], top_k=3)
        
        if matches:
            print(f"\n✅ Top {len(matches)} Job Matches:")
            for i, match in enumerate(matches, 1):
                print(f"\n  {i}. 💼 {match['job_title']} at {match['company']}")
                print(f"     📊 Match Score: {match['similarity_percentage']}")
                print(f"     🔑 Key Matches: {', '.join(match['matching_keywords'][:5])}")
                print(f"     💡 {match['explanation']}")
        else:
            print("❌ No matches found")

def demo_detailed_analysis(cli):
    """Demonstrate detailed match analysis"""
    print_section("DETAILED MATCH ANALYSIS")
    
    resumes = cli.resume_manager.get_all_resumes()
    if not resumes:
        print("❌ No resumes available for detailed analysis")
        return
    
    # Get the first resume and its best match
    test_resume = resumes[0]
    matches = cli.matching_engine.find_matches(test_resume['id'], top_k=1)
    
    if not matches:
        print("❌ No matches found for detailed analysis")
        return
    
    best_match = matches[0]
    
    print(f"🔍 Detailed Analysis for Resume: {test_resume['id']}")
    print(f"💼 Best Job Match: {best_match['job_title']} at {best_match['company']}")
    
    # Get detailed explanation
    explanation = cli.matching_engine.explain_match(test_resume['id'], best_match['job_id'])
    
    print(f"\n📊 Match Analysis:")
    print(f"   Overall Score: {explanation['similarity_percentage']}")
    print(f"   Assessment: {explanation['explanation']}")
    print(f"   Recommendation: {explanation['recommendation']}")
    
    print(f"\n🔧 Skill Analysis:")
    print(f"   Resume Skills: {', '.join(explanation['resume_skills'][:10])}")
    print(f"   Job Requirements: {', '.join(explanation['job_skills'][:10])}")
    
    if explanation['skill_overlap']:
        print(f"   ✅ Matching Skills: {', '.join(explanation['skill_overlap'])}")
    else:
        print("   ❌ No direct skill matches found")
    
    print(f"\n🔑 Top Matching Keywords:")
    for i, keyword in enumerate(explanation['matching_keywords'][:8], 1):
        print(f"   {i}. {keyword}")

def demo_system_statistics(cli):
    """Demonstrate system statistics and capabilities"""
    print_section("SYSTEM STATISTICS & CAPABILITIES")
    
    stats = cli.matching_engine.get_statistics()
    
    print("📈 System Performance:")
    print(f"   Total Documents Processed: {stats.get('total_documents', 0)}")
    print(f"   Vocabulary Size: {stats.get('vocabulary_size', 0)}")
    print(f"   Resumes in Database: {stats.get('total_resumes', 0)}")
    print(f"   Job Postings in Database: {stats.get('total_jobs', 0)}")
    print(f"   System Status: {stats.get('status', 'Unknown')}")
    
    print("\n🔧 Technical Features:")
    print("   ✅ TF-IDF Vectorization")
    print("   ✅ Cosine Similarity Matching")
    print("   ✅ Skill Extraction & Analysis")
    print("   ✅ Keyword Matching")
    print("   ✅ Real-time Match Scoring")
    print("   ✅ Detailed Match Explanations")
    print("   ✅ Kaggle Dataset Integration")

def demo_nlp_concepts(cli):
    """Demonstrate the NLP concepts being used"""
    print_section("NLP & INFORMATION RETRIEVAL CONCEPTS DEMONSTRATED")
    
    print("📚 Educational Value - This system demonstrates:")
    print("\n1. 🔤 Text Preprocessing:")
    print("   • Tokenization using NLTK")
    print("   • Stop word removal")
    print("   • Stemming with Porter Stemmer")
    print("   • Case normalization")
    
    print("\n2. 🔍 Feature Extraction:")
    print("   • TF-IDF (Term Frequency-Inverse Document Frequency)")
    print("   • N-gram analysis (unigrams and bigrams)")
    print("   • Vocabulary building and management")
    
    print("\n3. 📊 Similarity Calculation:")
    print("   • Cosine similarity between document vectors")
    print("   • Vector space model implementation")
    print("   • Ranking and scoring algorithms")
    
    print("\n4. 🎯 Information Retrieval:")
    print("   • Document matching and ranking")
    print("   • Relevance scoring")
    print("   • Query-document similarity")
    
    print("\n5. 💡 Practical Applications:")
    print("   • Resume-job matching")
    print("   • Skill gap analysis")
    print("   • Automated recruitment assistance")

def demo_interactive_features():
    """Demonstrate how to use the interactive features"""
    print_section("INTERACTIVE FEATURES AVAILABLE")
    
    print("🖥️  Command-Line Interface Features:")
    print("   1. 🔍 Find Job Matches - Select any resume and get ranked job matches")
    print("   2. 📄 Add New Resume - Input your own resume text for matching")
    print("   3. 💼 Add New Job - Create new job postings to match against")
    print("   4. 📊 View All Data - Browse all resumes and jobs in the system")
    print("   5. 🔍 Detailed Analysis - Get in-depth explanations for any match")
    
    print(f"\n🚀 To start the interactive application, run:")
    print(f"   python main.py")
    
    print(f"\n🧪 To run the test suite, run:")
    print(f"   python test_complete_system.py")

def main():
    """Run the complete demonstration"""
    try:
        # Initialize system
        cli = demo_system_initialization()
        
        # Show data overview
        demo_data_overview(cli)
        
        # Demonstrate matching
        demo_matching_functionality(cli)
        
        # Show detailed analysis
        demo_detailed_analysis(cli)
        
        # Show statistics
        demo_system_statistics(cli)
        
        # Explain NLP concepts
        demo_nlp_concepts(cli)
        
        # Show interactive features
        demo_interactive_features()
        
        print_header("DEMONSTRATION COMPLETE")
        print("🎉 The Smart Resume-Job Matching Search Engine is fully functional!")
        print("📚 This system successfully demonstrates core NLP and IR concepts")
        print("🚀 Ready for educational use and further development")
        print("=" * 70)
        
    except Exception as e:
        print(f"❌ Demo failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)