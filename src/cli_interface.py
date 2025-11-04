"""
Command-line interface for the Smart Resume-Job Matching Search Engine
"""

import sys
from typing import Optional
from src.resume_manager import ResumeManager
from src.job_manager import JobManager
from src.matching_engine import MatchingEngine

class CLIInterface:
    """Command-line interface for the resume-job matching system"""
    
    def __init__(self):
        self.resume_manager = ResumeManager()
        self.job_manager = JobManager()
        self.matching_engine = None
        self.is_initialized = False
    
    def initialize_system(self) -> None:
        """Initialize the system with sample data"""
        if self.is_initialized:
            return
        
        print("🚀 Initializing Smart Resume-Job Matching Search Engine...")
        print("=" * 60)
        
        # Load sample data
        self.resume_manager.load_data()
        self.job_manager.load_sample_jobs()
        
        # Initialize matching engine
        self.matching_engine = MatchingEngine(self.resume_manager, self.job_manager)
        
        print(f"✅ System initialized successfully!")
        print(f"📄 Loaded {self.resume_manager.get_resume_count()} resumes")
        print(f"💼 Loaded {self.job_manager.get_job_count()} job postings")
        print("=" * 60)
        
        self.is_initialized = True
    
    def run(self) -> None:
        """Main application loop"""
        self.initialize_system()
        
        while True:
            try:
                self.show_main_menu()
                choice = input("\nEnter your choice (1-5): ").strip()
                
                if choice == '1':
                    self.find_job_matches()
                elif choice == '2':
                    self.add_new_resume()
                elif choice == '3':
                    self.add_new_job()
                elif choice == '4':
                    self.view_all_data()
                elif choice == '5':
                    print("\n👋 Thank you for using the Resume-Job Matching Engine!")
                    sys.exit(0)
                else:
                    print("❌ Invalid choice. Please select 1-5.")
                
                input("\nPress Enter to continue...")
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                sys.exit(0)
            except Exception as e:
                print(f"❌ An error occurred: {e}")
                input("Press Enter to continue...")
    
    def show_main_menu(self) -> None:
        """Display the main menu"""
        print("\n" + "=" * 60)
        print("🎯 SMART RESUME-JOB MATCHING SEARCH ENGINE")
        print("=" * 60)
        print("1. 🔍 Find Job Matches for Resume")
        print("2. 📄 Add New Resume")
        print("3. 💼 Add New Job Posting")
        print("4. 📊 View All Data")
        print("5. 🚪 Exit")
        print("=" * 60)
    
    def find_job_matches(self) -> None:
        """Find and display job matches for a selected resume"""
        print("\n🔍 FIND JOB MATCHES")
        print("-" * 40)
        
        # Show available resumes
        resumes = self.resume_manager.get_all_resumes()
        if not resumes:
            print("❌ No resumes available. Please add a resume first.")
            return
        
        print("Available resumes:")
        for i, resume in enumerate(resumes, 1):
            category = resume.get('category', 'General')
            word_count = resume.get('metadata', {}).get('word_count', 0)
            print(f"{i}. [{category}] Resume {resume['id']} ({word_count} words)")
        
        # Get user selection
        try:
            choice = int(input(f"\nSelect resume (1-{len(resumes)}): "))
            if 1 <= choice <= len(resumes):
                selected_resume = resumes[choice - 1]
                self.display_matches_for_resume(selected_resume['id'])
            else:
                print("❌ Invalid selection.")
        except ValueError:
            print("❌ Please enter a valid number.")
    
    def display_matches_for_resume(self, resume_id: str) -> None:
        """Display job matches for a specific resume"""
        resume = self.resume_manager.get_resume(resume_id)
        if not resume:
            print("❌ Resume not found.")
            return
        
        print(f"\n📄 Resume: {resume_id} ({resume.get('category', 'General')})")
        print(f"🔧 Skills: {', '.join(resume['skills'][:8])}")
        print("-" * 60)
        
        # Find matches
        print("🔍 Finding matches...")
        matches = self.matching_engine.find_matches(resume_id, top_k=5)
        
        if not matches:
            print("❌ No job matches found.")
            return
        
        print(f"✅ Found {len(matches)} job matches:\n")
        
        for i, match in enumerate(matches, 1):
            self.display_match_summary(i, match)
        
        # Ask if user wants detailed explanation
        if matches:
            try:
                choice = input(f"\nEnter job number for detailed explanation (1-{len(matches)}) or press Enter to skip: ").strip()
                if choice and choice.isdigit():
                    job_num = int(choice)
                    if 1 <= job_num <= len(matches):
                        selected_match = matches[job_num - 1]
                        self.display_detailed_explanation(resume_id, selected_match['job_id'])
            except ValueError:
                pass
    
    def display_match_summary(self, rank: int, match: dict) -> None:
        """Display a summary of a job match"""
        print(f"{rank}. 💼 {match['job_title']} at {match['company']}")
        print(f"   📊 Match Score: {match['similarity_percentage']}")
        print(f"   🔑 Key Matches: {', '.join(match['matching_keywords'][:5])}")
        print(f"   💡 {match['explanation']}")
        print()
    
    def display_detailed_explanation(self, resume_id: str, job_id: str) -> None:
        """Display detailed explanation for a specific match"""
        explanation = self.matching_engine.explain_match(resume_id, job_id)
        
        print("\n" + "=" * 60)
        print("🔍 DETAILED MATCH ANALYSIS")
        print("=" * 60)
        print(f"💼 Job: {explanation['job_title']} at {explanation['company']}")
        print(f"📊 Overall Match: {explanation['similarity_percentage']}")
        print(f"💡 {explanation['explanation']}")
        print(f"🎯 Recommendation: {explanation['recommendation']}")
        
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
    
    def add_new_resume(self) -> None:
        """Add a new resume to the system"""
        print("\n📄 ADD NEW RESUME")
        print("-" * 40)
        
        print("Please enter the resume text (press Ctrl+D or Ctrl+Z when finished):")
        print("(Tip: Include skills, experience, education, and job titles)")
        print("-" * 40)
        
        resume_lines = []
        try:
            while True:
                line = input()
                resume_lines.append(line)
        except EOFError:
            pass
        
        resume_text = "\n".join(resume_lines).strip()
        
        if len(resume_text) < 50:
            print("❌ Resume text is too short. Please provide at least 50 characters.")
            return
        
        # Get category
        category = input("\nEnter resume category (e.g., Data Science, Software Engineering): ").strip()
        if not category:
            category = "General"
        
        # Add resume
        resume_id = self.resume_manager.add_resume(resume_text, category)
        
        # Refit the matching engine with new data
        self.matching_engine.fit_all_documents()
        
        print(f"✅ Resume added successfully with ID: {resume_id}")
        print(f"📊 Category: {category}")
        print(f"📝 Word count: {len(resume_text.split())}")
    
    def add_new_job(self) -> None:
        """Add a new job posting to the system"""
        print("\n💼 ADD NEW JOB POSTING")
        print("-" * 40)
        
        title = input("Job Title: ").strip()
        if not title:
            print("❌ Job title is required.")
            return
        
        company = input("Company Name: ").strip()
        if not company:
            print("❌ Company name is required.")
            return
        
        print("\nJob Description (press Ctrl+D or Ctrl+Z when finished):")
        print("(Include requirements, skills, responsibilities)")
        print("-" * 40)
        
        description_lines = []
        try:
            while True:
                line = input()
                description_lines.append(line)
        except EOFError:
            pass
        
        description = "\n".join(description_lines).strip()
        
        if len(description) < 50:
            print("❌ Job description is too short. Please provide at least 50 characters.")
            return
        
        # Add job
        job_id = self.job_manager.add_job(title, company, description)
        
        # Refit the matching engine with new data
        self.matching_engine.fit_all_documents()
        
        print(f"✅ Job posting added successfully with ID: {job_id}")
        print(f"💼 Title: {title}")
        print(f"🏢 Company: {company}")
        print(f"📝 Word count: {len(description.split())}")
    
    def view_all_data(self) -> None:
        """View all resumes and job postings in the system"""
        print("\n📊 ALL DATA OVERVIEW")
        print("=" * 60)
        
        # Show resumes
        resumes = self.resume_manager.get_all_resumes()
        print(f"📄 RESUMES ({len(resumes)} total):")
        print("-" * 30)
        
        if resumes:
            for resume in resumes:
                category = resume.get('category', 'General')
                word_count = resume.get('metadata', {}).get('word_count', 0)
                skills_preview = ', '.join(resume['skills'][:5])
                print(f"• {resume['id']} [{category}] - {word_count} words")
                print(f"  Skills: {skills_preview}...")
                print()
        else:
            print("  No resumes available.")
        
        # Show jobs
        jobs = self.job_manager.get_all_jobs()
        print(f"💼 JOB POSTINGS ({len(jobs)} total):")
        print("-" * 30)
        
        if jobs:
            for job in jobs:
                word_count = job.get('metadata', {}).get('word_count', 0)
                skills_preview = ', '.join(job['required_skills'][:5])
                print(f"• {job['title']} at {job['company']}")
                print(f"  ID: {job['id']} - {word_count} words")
                print(f"  Skills: {skills_preview}...")
                print()
        else:
            print("  No job postings available.")
        
        # Show system statistics
        if self.matching_engine:
            stats = self.matching_engine.get_statistics()
            print("🔧 SYSTEM STATISTICS:")
            print("-" * 30)
            print(f"• Total Documents: {stats.get('total_documents', 0)}")
            print(f"• Vocabulary Size: {stats.get('vocabulary_size', 0)}")
            print(f"• Status: {stats.get('status', 'Unknown')}")