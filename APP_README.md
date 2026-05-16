# Resume-Job Matcher: Web Application Documentation

A powerful, AI-driven web application that analyzes resumes and compares them with job descriptions using NLP and machine learning techniques. Get instant feedback on your resume's match score, missing skills, and actionable improvement suggestions.

## 🎯 Features

### Core Functionality
- **Resume Upload**: Support for PDF, DOCX, DOC, and TXT formats
- **Text Input**: Paste resumes and job descriptions directly
- **Smart Text Extraction**: Automatic text parsing from various document formats
- **NLP Analysis**: Lightweight preprocessing and scoring using regex-based tokenization and scikit-learn
- **TF-IDF Similarity**: Compute semantic similarity between documents
- **Skill Matching**: Identify matched and missing technical/soft skills
- **Match Scoring**: Generate comprehensive match scores (0-100%)

### Results & Insights
- **Overall Match Score**: Percentage-based compatibility rating
- **Match Status**: Visual status (Excellent/Good/Moderate/Poor)
- **Similarity Score**: TF-IDF based semantic similarity
- **Skill Match Percentage**: Percentage of required skills present in resume
- **Matched Skills**: List of skills present in both documents
- **Missing Skills**: List of required skills not in resume
- **Improvement Suggestions**: AI-generated recommendations to improve match

### User Interface
- **Clean, Modern Design**: Responsive UI built with HTML5, CSS3, JavaScript
- **Drag-and-Drop Upload**: Intuitive file upload experience
- **Real-time Validation**: Instant feedback on input quality
- **Visual Progress Indicators**: Animated loading and result displays
- **Character Count**: Monitor textarea input length
- **Mobile Responsive**: Optimized for desktop and mobile devices

## 📋 Technology Stack

### Backend
- **Framework**: Flask 2.3.3
- **Language**: Python 3.8+
- **File Processing**: pdfplumber, python-docx
- **NLP**: Custom text preprocessing plus scikit-learn
- **Machine Learning**: scikit-learn 1.3.0
- **Data Processing**: scikit-learn text vectorization and similarity scoring

### Frontend
- **Markup**: HTML5
- **Styling**: CSS3 (custom with no external dependencies)
- **Scripting**: Vanilla JavaScript (no frameworks)
- **Icons**: Font Awesome 6.0

### Infrastructure
- **Server**: Flask development/production server
- **Database**: None (stateless application)
- **File Storage**: Local filesystem (uploads folder)

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- 500MB disk space (for dependencies)

### Step 1: Clone or Download Project
```bash
cd c:\Users\157so\OneDrive\Desktop\ATS
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- Flask (web framework)
- scikit-learn (vectorization and similarity scoring)
- File processors (pdfplumber, python-docx)

### Step 4: Run the Application
```bash
python run_app.py
```

Output:
```
============================================================
  RESUME-JOB MATCHER - Web Application
============================================================

Starting application...
  Host: 0.0.0.0
  Port: 5000
  Debug: True

  Open your browser and navigate to:
  http://localhost:5000

============================================================
```

### Step 5: Open in Browser
Navigate to `http://localhost:5000` in your web browser.

## 📁 Project Structure

```
ATS/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── sample_data.py           # Sample resumes and job descriptions
│   ├── models/
│   │   ├── __init__.py
│   │   └── scoring_engine.py    # ML scoring logic
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── text_processor.py    # NLP text processing
│   │   └── file_handler.py      # File upload/extraction
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css        # Styling
│   │   ├── js/
│   │   │   └── main.js          # Frontend logic
│   ├── uploads/                 # Uploaded files (temp)
│   └── templates/
│       └── index.html           # Main HTML page
├── requirements.txt             # Python dependencies
├── run_app.py                   # Entry point
├── README.md                    # Documentation
└── QUICK_START.md              # Quick start guide
```

## 🎮 Usage Guide

### Method 1: Upload Resume File

1. **Click "Upload Resume" Tab**
   - Navigate to the upload tab if not already there

2. **Upload Resume**
   - Click the upload area or drag-drop a file
   - Supported formats: PDF, DOCX, DOC, TXT
   - Maximum file size: 10MB

3. **Enter Job Description**
   - Paste the job description text in the textarea
   - Minimum 50 characters required

4. **Click "Analyze Resume"**
   - System extracts text and performs analysis
   - Processing typically takes 2-5 seconds

5. **View Results**
   - Overall match score
   - Matched and missing skills
   - Improvement suggestions

### Method 2: Paste Resume Text

1. **Click "Paste Resume" Tab**
   - Switch to text input tab

2. **Enter Resume Text**
   - Paste your complete resume
   - Minimum 50 characters required

3. **Enter Job Description**
   - Paste the job description

4. **Click "Analyze Resume"**
   - Instant analysis without file upload

5. **Review Results**
   - Same detailed analysis as file upload

## 📊 Understanding Your Results

### Overall Score (0-100%)
- **80-100**: Excellent Match - Highly qualified for this role
- **60-79**: Good Match - Well qualified with some gaps
- **40-59**: Moderate Match - Qualified but missing skills
- **0-39**: Poor Match - Significant skill gaps

### Match Status
- **Excellent Match**: Your resume aligns very well with the job
- **Good Match**: Your resume is suitable for the role
- **Moderate Match**: Consider improving your resume
- **Poor Match**: Significant changes needed

### Component Scores

**Similarity Score**
- TF-IDF based semantic similarity (0-100%)
- Measures overall text relevance
- Higher = better content alignment

**Skill Match Percentage**
- Percentage of required skills in your resume
- Based on job description analysis
- Shows quantified skill overlap

### Skills Section

**Matched Skills**
- Skills present in both resume and job description
- Grouped by category (technical, soft skills, etc.)
- Highlighted for emphasis

**Missing Skills**
- Required skills not mentioned in resume
- Focus on adding these to improve match
- Prioritized by importance

### Suggestions
- Actionable recommendations for improvement
- Based on score analysis
- Tailored to your specific gaps

## 🔧 Advanced Configuration

### Adjust File Size Limit
Edit `app/__init__.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 20 * 1024 * 1024  # 20MB
```

### Change Port
Run with environment variable:
```bash
FLASK_PORT=8080 python run_app.py
```

### Production Mode
```bash
FLASK_ENV=production python run_app.py
```

### Customize Scoring Weights
Edit `app/models/scoring_engine.py`:
```python
final_score = (
    similarity["similarity_score"] * 0.50 +  # Adjust weights
    skill_percentage * 0.40 +
    content_relevance * 0.10
)
```

## 📝 API Documentation

### Endpoints

#### POST `/api/analyze`
Analyze resume from uploaded file.

**Request:**
```
Content-Type: multipart/form-data

resume_file: <binary file>
job_description: <text>
```

**Response:**
```json
{
  "success": true,
  "results": {
    "overall_score": 82.5,
    "match_status": "Excellent Match",
    "similarity_score": 78.3,
    "skill_match_percentage": 85.0,
    "matched_skills": ["python", "react", "aws"],
    "missing_skills": ["kubernetes", "docker"],
    "total_matched": 8,
    "total_missing": 2,
    "total_required": 10,
    "suggestions": ["Great match! Your resume..."]
  }
}
```

#### POST `/api/quick-analyze`
Analyze resume from text input.

**Request:**
```json
{
  "resume_text": "John Smith...",
  "job_description": "Senior Developer..."
}
```

**Response:**
Same as `/api/analyze`

#### GET `/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "message": "Resume Matcher API is running"
}
```

## 🧪 Testing

### Test with Sample Data
Sample resumes and job descriptions are included in `app/sample_data.py`.

```python
from app.sample_data import SAMPLE_RESUME_1, SAMPLE_JOB_DESCRIPTION_1
from app.models.scoring_engine import ScoringEngine

engine = ScoringEngine()
results = engine.generate_comprehensive_score(
    SAMPLE_RESUME_1,
    SAMPLE_JOB_DESCRIPTION_1
)
print(f"Score: {results['overall_score']}/100")
```

### Run Unit Tests
```bash
pytest tests/ -v
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5000
kill -9 <PID>
```

### PDF Extraction Issues
Ensure pdfplumber is installed:
```bash
pip install --upgrade pdfplumber
```

### DOCX Parsing Errors
Make sure file is a valid Word document:
```bash
pip install --upgrade python-docx
```

### Module Not Found Errors
Verify virtual environment is activated:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

## 🔒 Security Considerations

### File Upload Security
- Maximum file size: 10MB
- Allowed extensions: pdf, docx, doc, txt
- Files cleaned up after processing
- No persistent storage of uploaded files

### Input Validation
- Minimum text length: 50 characters
- Maximum text length: 5000 characters
- HTML/script injection prevention
- Safe file path handling

### Error Handling
- Generic error messages to users
- Detailed logging for debugging
- Graceful error recovery

## 📈 Performance

### Processing Time
- Text analysis: < 1 second
- File upload & extraction: 1-3 seconds
- Total analysis time: 2-5 seconds

### Optimization Tips
1. Use text input method for faster analysis
2. Keep job descriptions concise and relevant
3. Use PDF or DOCX for better extraction
4. Clean up temp files regularly

## 🚀 Deployment

### Local Testing
```bash
python run_app.py
```

### Production with Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

### Docker Deployment
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "run_app.py"]
```

### Cloud Deployment
Compatible with:
- Heroku
- AWS Elastic Beanstalk
- Google Cloud Run
- Azure App Service
- DigitalOcean App Platform

## 📚 Additional Resources

### NLP Concepts
- [TF-IDF Explanation](https://en.wikipedia.org/wiki/Tf%E2%80%93idf)
- [Cosine Similarity](https://en.wikipedia.org/wiki/Cosine_similarity)
- [scikit-learn Text Processing](https://scikit-learn.org/)

### Flask Resources
- [Flask Official Documentation](https://flask.palletsprojects.com/)
- [Flask File Uploads](https://flask.palletsprojects.com/patterns/fileuploads/)
- [Flask Best Practices](https://flask.palletsprojects.com/patterns/)

## 🎓 Learning Resources

This project demonstrates:
- Web application architecture
- File upload handling
- NLP and text processing
- Machine learning model implementation
- RESTful API design
- Frontend-backend integration
- Modern web development practices

## 🤝 Contributing

Contributions are welcome! Areas for enhancement:
- [ ] Spell checking
- [ ] Grammar analysis
- [ ] Format compliance checking
- [ ] ATS keyword detection
- [ ] Resume scoring best practices
- [ ] User authentication
- [ ] Result history tracking
- [ ] Export to PDF/Excel
- [ ] Integration with job boards
- [ ] Mobile app version

## 📄 License

This project is provided for educational and professional use.

## 💡 Tips for Best Results

### Resume Optimization
1. **Use Relevant Keywords**: Include job-specific terminology
2. **Clear Formatting**: Organize content with proper sections
3. **Quantify Achievements**: Add metrics and numbers
4. **Keep It Concise**: Focus on most relevant experience
5. **Proofread**: Ensure no spelling or grammar errors

### Job Description Tips
1. **Complete Description**: Provide full job posting
2. **Include Requirements**: List all technical requirements
3. **Mention Technologies**: Be specific with tools/frameworks
4. **Skills Section**: If available, clearly state required skills

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review sample data for format
3. Verify all dependencies installed
4. Check browser console for errors
5. Review Flask logs for server errors

## 🎉 Thank You

Thank you for using Resume-Job Matcher! We hope this tool helps you improve your resume and land your dream job. Good luck! 🚀
