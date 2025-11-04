# Smart Resume-Job Matching Search Engine

A Python-based NLP application that demonstrates core information retrieval and natural language processing concepts through practical resume-job matching functionality.

## 🎯 Project Overview

This system matches job seekers' resumes with relevant job postings using:
- **TF-IDF Vectorization** for feature extraction
- **Cosine Similarity** for document matching
- **NLTK** for text preprocessing
- **Scikit-learn** for machine learning components

## 🚀 Features

### Core Functionality
- ✅ **Resume Processing**: Extract skills, preprocess text, create feature vectors
- ✅ **Job Matching**: Find best job matches for any resume with similarity scores
- ✅ **Skill Analysis**: Identify skill overlaps and gaps
- ✅ **Detailed Explanations**: Understand why jobs match with specific reasoning

### Technical Features
- ✅ **TF-IDF Vectorization**: Convert text to numerical features
- ✅ **Cosine Similarity**: Calculate document similarity scores
- ✅ **Text Preprocessing**: Tokenization, stemming, stop word removal
- ✅ **Skill Extraction**: Identify technical skills from text
- ✅ **Real-time Matching**: Instant similarity calculations
- ✅ **Kaggle Dataset Integration**: Load real-world resume data

### User Interface
- ✅ **Interactive CLI**: Easy-to-use command-line interface
- ✅ **Match Visualization**: Clear display of results with percentages
- ✅ **Data Management**: Add new resumes and job postings
- ✅ **System Statistics**: View system performance metrics

## 📋 Requirements

```
nltk>=3.8
scikit-learn>=1.3.0
pandas>=2.0.0
numpy>=1.24.0
```

## 🛠️ Installation & Setup

1. **Clone or download the project files**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK data:**
   ```bash
   python setup_nltk.py
   ```

4. **Optional: Add Kaggle dataset**
   - Download the "Resume Dataset Structured" from Kaggle
   - Place CSV files in the `data/` directory
   - The system will automatically use real resume data if available

## 🎮 Usage

### Run the Interactive Application
```bash
python main.py
```

### Run the Complete Demo
```bash
python demo.py
```

### Run Tests
```bash
python test_complete_system.py
```

## 📊 Demo Output Example

```
🎯 SMART RESUME-JOB MATCHING SEARCH ENGINE DEMO
==================================================

📋 DATA OVERVIEW
--------------------------------------------------
📄 Total Resumes: 15
💼 Total Job Postings: 6

🔍 Finding matches for Data Science Professional
📋 Resume Skills: python, machine learning, tensorflow, sql...

✅ Top 3 Job Matches:

  1. 💼 Data Scientist at Analytics Pro Inc
     📊 Match Score: 51.1%
     🔑 Key Matches: data, machine learning, python, sql, tensorflow
     💡 Good match with solid overlap in key requirements

  2. 💼 Machine Learning Engineer at AI Innovations Lab
     📊 Match Score: 22.5%
     🔑 Key Matches: machine learning, python, tensorflow, pytorch
     💡 Limited match with minimal overlap in requirements
```

## 🏗️ Project Structure

```
├── src/
│   ├── text_processor.py      # Text preprocessing and skill extraction
│   ├── feature_extractor.py   # TF-IDF vectorization and similarity
│   ├── resume_manager.py      # Resume data management
│   ├── job_manager.py         # Job posting management
│   ├── matching_engine.py     # Core matching algorithms
│   └── cli_interface.py       # Command-line interface
├── data/
│   ├── sample_resumes.py      # Sample resume data
│   └── sample_jobs.py         # Sample job postings
├── main.py                    # Application entry point
├── demo.py                    # Complete demonstration script
├── test_complete_system.py    # Comprehensive test suite
└── README.md                  # This file
```

## 🧪 Educational Value

This project demonstrates key NLP and Information Retrieval concepts:

### 1. Text Preprocessing
- **Tokenization**: Breaking text into individual words
- **Stop Word Removal**: Filtering common words
- **Stemming**: Reducing words to root forms
- **Normalization**: Converting to lowercase, cleaning

### 2. Feature Extraction
- **TF-IDF**: Term Frequency-Inverse Document Frequency weighting
- **Vectorization**: Converting text to numerical vectors
- **N-grams**: Using unigrams and bigrams for better matching

### 3. Similarity Calculation
- **Cosine Similarity**: Measuring angle between document vectors
- **Vector Space Model**: Representing documents in high-dimensional space
- **Ranking**: Ordering results by relevance scores

### 4. Information Retrieval
- **Document Matching**: Finding relevant documents for queries
- **Relevance Scoring**: Quantifying match quality
- **Result Ranking**: Presenting best matches first

## 🔧 Technical Implementation

### Core Components

1. **TextProcessor**: Handles all text preprocessing using NLTK
2. **FeatureExtractor**: Implements TF-IDF vectorization with scikit-learn
3. **MatchingEngine**: Calculates similarities and ranks matches
4. **ResumeManager**: Manages resume data and Kaggle dataset integration
5. **JobManager**: Handles job posting data and sample jobs
6. **CLIInterface**: Provides user-friendly command-line interaction

### Key Algorithms

- **TF-IDF Calculation**: `sklearn.feature_extraction.text.TfidfVectorizer`
- **Cosine Similarity**: `sklearn.metrics.pairwise.cosine_similarity`
- **Text Processing**: NLTK tokenization, stemming, and stop word removal

## 📈 Performance

- **Response Time**: < 2 seconds for matching operations
- **Memory Usage**: Optimized for small to medium datasets (10-100 documents)
- **Scalability**: Designed for educational use, can be extended for larger datasets

## 🎓 Learning Outcomes

After exploring this project, you will understand:

1. **How TF-IDF works** and why it's effective for document similarity
2. **Text preprocessing techniques** and their importance
3. **Vector space models** for information retrieval
4. **Cosine similarity** for measuring document similarity
5. **Practical NLP applications** in recruitment and matching systems

## 🚀 Future Enhancements

Potential improvements for advanced learning:
- **Deep Learning**: Use word embeddings (Word2Vec, BERT)
- **Advanced NLP**: Named entity recognition, sentiment analysis
- **Web Interface**: Flask/Django web application
- **Database Integration**: PostgreSQL or MongoDB storage
- **API Development**: RESTful API for integration
- **Machine Learning**: Classification models for job categories

## 📝 License

This project is created for educational purposes. Feel free to use and modify for learning and teaching NLP concepts.

## 🤝 Contributing

This is an educational project. Suggestions for improvements or additional features that enhance learning are welcome!

---

**Built with ❤️ for NLP Education**