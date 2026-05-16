# Getting Started with Resume-Job Matcher Web App

## ⚡ Quick Start (5 Minutes)

### 1. Install & Activate Environment
```bash
cd ATS
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Application
```bash
python run_app.py
```

### 4. Open Browser
Visit: `http://localhost:5000`

That's it! Your application is now running.

## 🎯 First Time Usage

### Try the Sample Data
1. Go to **Paste Resume** tab
2. Copy sample resume from `app/sample_data.py` → `SAMPLE_RESUME_1`
3. Copy sample job from `app/sample_data.py` → `SAMPLE_JOB_DESCRIPTION_1`
4. Click **Analyze Resume**

Expected result: a strong match score, depending on the scoring weights and extracted skills.

### Upload Your Own Files
1. Click **Upload Resume** tab
2. Select your resume file (PDF/DOCX/TXT)
3. Paste job description
4. Click **Analyze Resume**
5. Review results

## 📊 Understanding Scores

| Score | Status | Meaning |
|-------|--------|---------|
| 80-100% | Excellent | Perfect fit for the role |
| 60-79% | Good | Well qualified |
| 40-59% | Moderate | Needs improvement |
| 0-39% | Poor | Significant gaps |

## 🛠️ Troubleshooting

**Port 5000 already in use?**
```bash
python run_app.py  # Uses http://localhost:5000
# Or change port:
FLASK_PORT=8000 python run_app.py  # Uses http://localhost:8000
```

**Module import errors?**
```bash
# Make sure venv is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

**Can't read PDF/DOCX?**
```bash
pip install --upgrade pdfplumber python-docx
```

## 📁 Project Layout

```
ATS/
├── app/
│   ├── templates/          # HTML pages
│   ├── static/            # CSS, JavaScript
│   ├── utils/             # Text processing
│   ├── models/            # Scoring engine
│   └── uploads/           # Temp file storage
├── run_app.py             # Start here!
├── requirements.txt       # Dependencies
└── APP_README.md         # Full documentation
```

## 🔍 What's Happening Behind the Scenes

1. **File Upload** → Extracts text from PDF/DOCX
2. **Text Processing** → Cleans and tokenizes text
3. **NLP Analysis** → Converts to TF-IDF vectors
4. **Similarity Scoring** → Computes cosine similarity
5. **Skill Matching** → Identifies matching/missing skills
6. **Results** → Displays score and suggestions

## 💡 Tips

- **Longer descriptions = better analysis** (minimum 50 chars)
- **Use technical terms** from job posting in resume
- **Text paste method** is faster than file upload
- **Refresh results** with "New Analysis" button

## 🎓 Next Steps

1. Try with different resumes
2. Experiment with various job descriptions
3. Review suggestions to improve your resume
4. Explore the code to understand how it works

## ❓ FAQ

**Q: What file formats are supported?**
A: PDF, DOCX, DOC, TXT (max 10MB)

**Q: How long does analysis take?**
A: Usually 2-5 seconds depending on file size

**Q: Is my data saved?**
A: No, files are automatically deleted after analysis

**Q: Can I run this on a server?**
A: Yes! Use Gunicorn or Docker (see APP_README.md)

**Q: How accurate are the scores?**
A: Good for relative comparison. Machine learning algorithms provide general guidance.

## 🚀 Ready to Deploy?

For production deployment, see the "Deployment" section in `APP_README.md`

Happy analyzing! 🎉
