# Complete Setup & Deployment Guide

## Overview

You now have a fully-functional Resume-Job Matcher web application with the following components:

### ✅ Completed Components

1. **Backend (Flask)**
   - RESTful API with file upload and text analysis endpoints
   - Error handling and validation
   - Static file serving

2. **Frontend (HTML/CSS/JavaScript)**
   - Modern, responsive single-page interface
   - Tab-based navigation (Upload vs. Paste)
   - Real-time feedback and loading animations
   - Result visualization with charts and metrics

3. **NLP & Machine Learning**
   - Text preprocessing with NLTK
   - TF-IDF vectorization for similarity scoring
   - Skill extraction and matching
   - Comprehensive scoring engine

4. **File Handling**
   - Multi-format support (PDF, DOCX, DOC, TXT)
   - Secure file upload with size limits
   - Automatic cleanup after processing

5. **Documentation**
   - Full API documentation
   - User guides
   - Troubleshooting section
   - Sample data for testing

---

## Quick Start (3 Steps)

### Step 1: Navigate to Project
```bash
cd c:\Users\157so\OneDrive\Desktop\ATS
```

### Step 2: Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Step 3: Run Application
```bash
python run_app.py
```

### Step 4: Open Browser
Visit: `http://localhost:5000`

---

## Detailed Setup Instructions

### Prerequisites
- Python 3.8+ (Already installed: 3.13.13)
- Virtual Environment (Already created)
- pip (Already configured)

### Installation Steps

#### 1. Navigate to Project Directory
```bash
cd c:\Users\157so\OneDrive\Desktop\ATS
```

#### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

When activated, your prompt should show `(venv)` prefix.

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

Dependencies installed:
- Flask 2.3.3 - Web framework
- pdfplumber 0.9.0 - PDF text extraction
- python-docx 0.8.11 - DOCX text extraction
- nltk 3.8.1 - NLP preprocessing
- scikit-learn 1.3.0 - ML/TF-IDF
- numpy 1.24.3 - Numerical computing
- pandas 2.0.3 - Data processing

#### 4. Run Application
```bash
python run_app.py
```

Expected output:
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

#### 5. Access Application
Open your web browser and navigate to: **http://localhost:5000**

---

## Project Directory Structure

```
ATS/
├── app/
│   ├── __init__.py                          # Flask app factory
│   ├── sample_data.py                       # Sample resumes and jobs
│   ├── models/
│   │   ├── __init__.py
│   │   └── scoring_engine.py               # ML scoring logic (TF-IDF, Cosine similarity)
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── text_processor.py               # NLTK text processing
│   │   └── file_handler.py                 # File upload/extraction
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css                  # Modern responsive styling
│   │   ├── js/
│   │   │   └── main.js                    # Frontend logic
│   │   └── uploads/                        # Temporary uploaded files
│   └── templates/
│       └── index.html                      # Single-page application
├── requirements.txt                         # Dependencies
├── run_app.py                              # Flask entry point
├── start.py                                # Alternative starter
├── APP_README.md                           # Full documentation
├── APP_QUICK_START.md                      # Quick start guide
├── SETUP_GUIDE.md                          # This file
├── .venv/                                   # Virtual environment
└── README.md                               # Original ATS docs
```

---

## Using the Application

### Method 1: Upload Resume File

1. **Click "Upload Resume" Tab** at the top
2. **Upload Your Resume**
   - Click the upload area or drag-drop a file
   - Supported: PDF, DOCX, DOC, TXT
   - Max size: 10MB
3. **Enter Job Description**
   - Paste the complete job posting in the textarea
   - Minimum 50 characters required
4. **Click "Analyze Resume"**
   - Processing takes 2-5 seconds
5. **View Results**
   - Overall match score (0-100%)
   - Match status (Excellent/Good/Moderate/Poor)
   - Matched skills list
   - Missing skills list
   - Improvement suggestions

### Method 2: Paste Resume Text

1. **Click "Paste Resume" Tab**
2. **Paste Resume Text**
   - Enter or paste your complete resume
   - Minimum 50 characters
3. **Paste Job Description**
   - Enter the complete job description
   - Minimum 50 characters
4. **Click "Analyze Resume"**
   - Instant analysis (no file needed)
5. **Review Results**
   - Same detailed analysis as file upload

### Interpret Your Results

**Overall Score Scale:**
- **80-100%**: Excellent Match - Perfect fit for the role
- **60-79%**: Good Match - Well qualified
- **40-59%**: Moderate Match - Some gaps
- **0-39%**: Poor Match - Needs improvement

**Key Metrics:**
- **Similarity Score**: TF-IDF based text relevance (0-100%)
- **Skill Match %**: Percentage of required skills in resume
- **Matched Skills**: Skills present in both documents
- **Missing Skills**: Required skills not in resume

---

## API Endpoints

### 1. Main Page
- **URL**: `/`
- **Method**: GET
- **Returns**: Single-page application HTML

### 2. File Upload Analysis
- **URL**: `/api/analyze`
- **Method**: POST
- **Body**: multipart/form-data
  - `resume_file`: Binary file (PDF/DOCX/TXT)
  - `job_description`: Text string

### 3. Text Analysis
- **URL**: `/api/quick-analyze`
- **Method**: POST
- **Body**: JSON
  ```json
  {
    "resume_text": "Your resume...",
    "job_description": "Job posting..."
  }
  ```

### 4. Health Check
- **URL**: `/health`
- **Method**: GET
- **Returns**: JSON health status

---

## Testing with Sample Data

Sample resumes and job descriptions are included in `app/sample_data.py`:

1. **Sample 1**: Full Stack Developer (Senior) vs Job Description
2. **Sample 2**: Marketing Manager vs Data Science Role (mismatch example)
3. **Sample 3**: Backend Engineer (Junior) vs Backend Role

### Test in Web App:
1. Go to "Paste Resume" tab
2. Copy `SAMPLE_RESUME_1` from `app/sample_data.py`
3. Copy `SAMPLE_JOB_DESCRIPTION_1` from `app/sample_data.py`
4. Click "Analyze Resume"
5. Expected result: ~80% match score

---

## Configuration & Customization

### Change Port
```bash
# Run on port 8000 instead of 5000
FLASK_PORT=8000 python run_app.py
```

### Production Mode
```bash
# Disable debug mode for production
FLASK_ENV=production python run_app.py
```

### Adjust File Size Limit
Edit `app/__init__.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 20 * 1024 * 1024  # 20MB instead of 10MB
```

### Customize Scoring Weights
Edit `app/models/scoring_engine.py` - `generate_comprehensive_score()` method:
```python
final_score = (
    similarity["similarity_score"] * 0.50 +  # Change these weights
    skill_percentage * 0.40 +
    content_relevance * 0.10
)
```

### Expand Skill Database
Edit `app/utils/text_processor.py` - `_load_technical_keywords()` method:
```python
"your_category": [
    "skill1", "skill2", "skill3",
],
```

---

## Troubleshooting

### Issue: Port 5000 Already in Use

**Windows:**
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID)
taskkill /PID <PID> /F

# Or use different port
FLASK_PORT=5001 python run_app.py
```

**macOS/Linux:**
```bash
# Find process
lsof -i :5000

# Kill process
kill -9 <PID>
```

### Issue: Virtual Environment Not Activated

**Windows:**
```bash
venv\Scripts\activate  # Should show (venv) in prompt
```

**macOS/Linux:**
```bash
source venv/bin/activate  # Should show (venv) in prompt
```

### Issue: Module Not Found Errors

**Solution:**
```bash
# Ensure venv is activated, then:
pip install -r requirements.txt

# If still failing:
pip install --upgrade --force-reinstall Flask numpy scikit-learn
```

### Issue: PDF/DOCX Not Extracting

**Solution:**
```bash
# Verify libraries are installed:
pip install --upgrade pdfplumber python-docx

# Test with a simple text file instead
```

### Issue: Flask Not Starting

**Check logs:**
```bash
# Run with verbose output
FLASK_ENV=development python run_app.py
```

**Common causes:**
- Port already in use (see above)
- Dependencies not installed
- Python path issues
- Virtual environment not activated

---

## Production Deployment

### Option 1: Gunicorn (Recommended)
```bash
pip install gunicorn

# Run with 4 workers
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

### Option 2: Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY . .

RUN pip install -r requirements.txt

CMD ["python", "run_app.py"]
```

Build and run:
```bash
docker build -t resume-matcher .
docker run -p 5000:5000 resume-matcher
```

### Option 3: Cloud Platforms

Platforms that support Flask apps:
- Heroku
- AWS Elastic Beanstalk
- Google Cloud Run
- Azure App Service
- PythonAnywhere
- Replit

---

## Performance Tips

1. **Text Input Method**: Faster than file upload (no extraction needed)
2. **Keep Job Descriptions Concise**: Focus on core requirements
3. **Use PDF/DOCX**: Better extraction than TXT
4. **Clean Text**: Remove formatting, extra whitespace
5. **Regular Cleanup**: Delete files from `app/uploads/`

---

## Features Summary

### Core Features Implemented
- ✅ Resume file upload (PDF, DOCX, DOC, TXT)
- ✅ Job description text input
- ✅ Text extraction from documents
- ✅ NLP text preprocessing
- ✅ TF-IDF similarity scoring
- ✅ Skill matching and extraction
- ✅ Missing skills identification
- ✅ Improvement suggestions
- ✅ Results visualization
- ✅ Mobile responsive design
- ✅ Error handling
- ✅ File validation

### API Features
- ✅ File upload endpoint
- ✅ Text analysis endpoint
- ✅ Health check endpoint
- ✅ JSON responses
- ✅ Error handling

### Frontend Features
- ✅ Modern UI/UX design
- ✅ Tab-based navigation
- ✅ Drag-drop file upload
- ✅ Real-time character count
- ✅ Loading animations
- ✅ Result cards
- ✅ Skill badges
- ✅ Responsive layout

### Bonus Features
- ✅ Sample data included
- ✅ Comprehensive documentation
- ✅ API documentation
- ✅ Troubleshooting guide
- ✅ Deployment instructions

---

## Technology Stack Details

### Backend
- **Framework**: Flask 2.3.3
- **Python Version**: 3.8+ (Using 3.13.13)
- **File Processing**: pdfplumber, python-docx
- **NLP**: NLTK (Natural Language Toolkit)
- **ML**: scikit-learn (TF-IDF, Cosine Similarity)
- **Data**: pandas, numpy

### Frontend
- **Markup**: HTML5
- **Styling**: CSS3 (No external frameworks)
- **Scripting**: Vanilla JavaScript (ES6+)
- **Icons**: Font Awesome 6.0

### External Libraries
- None required for frontend (pure HTML/CSS/JS)
- All backend dependencies in `requirements.txt`

---

## Support & Resources

### Documentation Files
- `APP_README.md` - Full feature documentation
- `APP_QUICK_START.md` - 5-minute quick start
- `SETUP_GUIDE.md` - This file (complete setup)
- `QUICK_START.md` - Original CLI version docs

### Learning Resources
- Flask: https://flask.palletsprojects.com/
- scikit-learn: https://scikit-learn.org/
- NLTK: https://www.nltk.org/
- TF-IDF: https://en.wikipedia.org/wiki/Tf%E2%80%93idf

### Next Steps
1. ✅ Start the application
2. ✅ Test with sample data
3. ✅ Upload your own resume
4. ✅ Try different job descriptions
5. ✅ Implement improvements based on suggestions

---

## Checklist for Running

- [ ] Navigate to project folder
- [ ] Activate virtual environment
- [ ] Run `python run_app.py`
- [ ] Open `http://localhost:5000`
- [ ] Test with sample data
- [ ] Upload your own files
- [ ] Review results and suggestions

---

**You're all set! Your Resume-Job Matcher application is ready to use.** 🚀

Questions? Check the documentation files or review the code comments for detailed implementation information.
