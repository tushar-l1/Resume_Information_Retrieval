"""
Resume management module for handling resume data
"""

from typing import Dict, List, Optional
import uuid
import pandas as pd
import os
from data.sample_resumes import SAMPLE_RESUMES
from src.text_processor import TextProcessor

class ResumeManager:
    """Manages resume data loading, processing, and storage"""
    
    def __init__(self):
        self.resumes = {}
        self.text_processor = TextProcessor()
        self.processed_resumes = {}
    

    
    def load_sample_data(self) -> None:
        """Load sample resume data for demonstration"""
        print("Loading sample resume data...")
        
        for resume_data in SAMPLE_RESUMES:
            self.add_resume_from_data(resume_data)
        
        print(f"Loaded {len(self.resumes)} sample resumes")
    
    def load_data(self) -> None:
        """Load resume data - try Kaggle structured data first, fallback to samples"""
        if not self.load_kaggle_structured_data():
            print("Falling back to sample data...")
            self.load_sample_data()
    
    def add_resume_from_data(self, resume_data: Dict) -> str:
        """
        Add a resume from structured data
        
        Args:
            resume_data: Dictionary containing resume information
            
        Returns:
            Resume ID
        """
        resume_id = resume_data["id"]
        
        # Store original resume
        self.resumes[resume_id] = {
            "id": resume_id,
            "category": resume_data.get("category", "General"),
            "original_text": resume_data["text"].strip(),
            "skills": self.text_processor.extract_skills(resume_data["text"]),
            "metadata": {
                "category": resume_data.get("category", "General"),
                "word_count": len(resume_data["text"].split())
            }
        }
        
        # Process text for feature extraction
        processed_text = self.text_processor.preprocess_text(resume_data["text"])
        self.processed_resumes[resume_id] = processed_text
        
        return resume_id    

    def add_resume(self, text: str, category: str = "General") -> str:
        """
        Add a new resume from text input
        
        Args:
            text: Resume text content
            category: Resume category
            
        Returns:
            Resume ID
        """
        resume_id = f"resume_{str(uuid.uuid4())[:8]}"
        
        # Store original resume
        self.resumes[resume_id] = {
            "id": resume_id,
            "category": category,
            "original_text": text.strip(),
            "skills": self.text_processor.extract_skills(text),
            "metadata": {
                "category": category,
                "word_count": len(text.split())
            }
        }
        
        # Process text for feature extraction
        processed_text = self.text_processor.preprocess_text(text)
        self.processed_resumes[resume_id] = processed_text
        
        return resume_id
    
    def load_kaggle_structured_data(self, data_dir: str = "data", max_resumes: int = 15) -> bool:
        """
        Load resume data from Kaggle structured dataset
        
        Args:
            data_dir: Directory containing the CSV files
            max_resumes: Maximum number of resumes to load
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Check if required files exist
            required_files = ['01_people.csv', '04_experience.csv', '05_person_skills.csv']
            for file in required_files:
                if not os.path.exists(os.path.join(data_dir, file)):
                    print(f"Required file {file} not found in {data_dir}")
                    return False
            
            print("Loading Kaggle structured resume dataset...")
            
            # Load all CSV files
            people_df = pd.read_csv(os.path.join(data_dir, '01_people.csv'))
            experience_df = pd.read_csv(os.path.join(data_dir, '04_experience.csv'))
            person_skills_df = pd.read_csv(os.path.join(data_dir, '05_person_skills.csv'))
            
            # Get subset of people
            people_subset = people_df.head(max_resumes)
            
            for _, person in people_subset.iterrows():
                person_id = person['person_id']
                name = person['name']
                
                # Get experience for this person
                person_exp = experience_df[experience_df['person_id'] == person_id]
                
                # Get skills for this person
                person_skills = person_skills_df[person_skills_df['person_id'] == person_id]
                
                # Build resume text
                resume_text = self._build_resume_text(name, person_exp, person_skills)
                
                if len(resume_text.split()) < 20:  # Skip very short resumes
                    continue
                
                resume_id = f"kaggle_resume_{person_id:03d}"
                
                # Store original resume
                self.resumes[resume_id] = {
                    "id": resume_id,
                    "category": "Professional",  # Default category
                    "original_text": resume_text.strip(),
                    "skills": self.text_processor.extract_skills(resume_text),
                    "metadata": {
                        "category": "Professional",
                        "word_count": len(resume_text.split()),
                        "person_id": person_id,
                        "name": name
                    }
                }
                
                # Process text for feature extraction
                processed_text = self.text_processor.preprocess_text(resume_text)
                self.processed_resumes[resume_id] = processed_text
            
            print(f"Successfully loaded {len(self.resumes)} resumes from Kaggle structured dataset")
            return True
            
        except Exception as e:
            print(f"Error loading Kaggle structured dataset: {e}")
            return False
    
    def _build_resume_text(self, name: str, experience_df: pd.DataFrame, skills_df: pd.DataFrame) -> str:
        """
        Build resume text from structured data
        
        Args:
            name: Person's name
            experience_df: Experience data for the person
            skills_df: Skills data for the person
            
        Returns:
            Formatted resume text
        """
        resume_parts = [f"{name} - Professional Resume\n"]
        
        # Add experience section
        if not experience_df.empty:
            resume_parts.append("EXPERIENCE:")
            for _, exp in experience_df.iterrows():
                title = exp.get('title', 'Professional')
                company = exp.get('company', 'Company')
                start_date = exp.get('start_date', '')
                end_date = exp.get('end_date', '')
                location = exp.get('location', '')
                
                exp_text = f"• {title}"
                if company and str(company) != 'nan':
                    exp_text += f" at {company}"
                if start_date and str(start_date) != 'nan':
                    exp_text += f" ({start_date}"
                    if end_date and str(end_date) != 'nan':
                        exp_text += f" - {end_date})"
                    else:
                        exp_text += " - Present)"
                if location and str(location) != 'nan':
                    exp_text += f" - {location}"
                
                resume_parts.append(exp_text)
            resume_parts.append("")
        
        # Add skills section
        if not skills_df.empty:
            resume_parts.append("SKILLS:")
            skills_list = skills_df['skill'].dropna().tolist()
            if skills_list:
                skills_text = ", ".join(skills_list[:15])  # Limit to first 15 skills
                resume_parts.append(skills_text)
        
        return "\n".join(resume_parts)
    
    def get_resume(self, resume_id: str) -> Optional[Dict]:
        """Get resume by ID"""
        return self.resumes.get(resume_id)
    
    def get_all_resumes(self) -> List[Dict]:
        """Get all resumes"""
        return list(self.resumes.values())
    
    def get_processed_resumes(self) -> Dict[str, List[str]]:
        """Get all processed resume texts"""
        return self.processed_resumes
    
    def get_resume_count(self) -> int:
        """Get total number of resumes"""
        return len(self.resumes)