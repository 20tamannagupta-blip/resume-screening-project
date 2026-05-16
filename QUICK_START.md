# QUICK START GUIDE

## Getting Started with ATS Resume Score Calculator

### 1. Run the Application

```bash
python main.py
```

### 2. Interactive Menu

The application will show a menu with these options:

```
1. Calculate ATS Score
2. Job Matching Analysis
3. Exit
```

### 3. Calculate ATS Score

- Select option 1
- Choose to either:
  - Enter a file path (TXT, PDF, DOCX)
  - Paste content directly
- Repeat for job description
- View detailed scoring results

### 4. Job Matching Analysis

- Select option 2
- Provide resume content
- Provide job description
- Get comprehensive matching analysis

## Sample Usage

### Using Sample Files

The project includes sample files in the `data/` folder:
- `sample_resume.txt` - Example resume
- `sample_job_description.txt` - Example job posting

### Direct Input Example

When prompted, you can paste content directly:

```
Paste content (press Enter twice when done):
Senior Software Engineer with 10 years of experience
Skilled in Python, Java, and AWS
Leadership and team management background
...
[Press Enter twice to finish]
```

## Understanding Your Score

### Score Breakdown

- **90-100**: Excellent - Highly qualified for the role
- **70-89**: Good - Well qualified with some gaps
- **50-69**: Fair - Qualified but missing key requirements
- **Below 50**: Poor - Significant skill gaps

### Component Scores Explained

1. **Keyword Match** (40%): How many job requirements are in your resume
2. **Formatting** (15%): Structure, bullet points, organization
3. **Structure** (20%): Logical flow and clear sections
4. **Content Quality** (15%): Action verbs, metrics, specificity
5. **Readability** (10%): Sentence length, vocabulary variety

## Tips for Better Scores

### Keyword Matching
- Include all relevant technical skills from job description
- Use industry-specific terminology
- Highlight both technical and soft skills

### Formatting
- Use clear section headers (Experience, Education, Skills)
- Use bullet points for accomplishments
- Keep consistent formatting
- Maintain proper spacing

### Content Quality
- Start bullet points with action verbs (Developed, Led, Implemented)
- Include quantifiable achievements (30% improvement, 5M users)
- Be specific about technologies and frameworks
- Show impact and results

### Structure
- Start with contact information
- Follow with summary or objective
- List experience in reverse chronological order
- Include education and certifications
- End with skills section

## Advanced Usage

### Programmatic API

```python
from src.ats_calculator import ATSCalculator
from src.job_matcher import JobMatcher

# Calculate ATS Score
calculator = ATSCalculator()
score = calculator.calculate_score(resume_text, job_description)

# Get job matching analysis
matcher = JobMatcher()
match = matcher.match_resume_to_job(resume_text, job_description)
```

### Parse Resume Files

```python
from src.resume_parser import ResumeParser

parser = ResumeParser("path/to/resume.pdf")
text = parser.parse()
sections = parser.extract_sections(text)
```

### Extract Keywords

```python
from src.keyword_analyzer import KeywordAnalyzer

analyzer = KeywordAnalyzer()
keywords = analyzer.extract_keywords(text)
print(keywords)  # {'technical': [...], 'soft': [...]}
```

## Troubleshooting

### PDF Parsing Issues
- Ensure pdfplumber is installed: `pip install pdfplumber`
- Try converting PDF to text format first

### DOCX Parsing Issues
- Ensure python-docx is installed: `pip install python-docx`
- Check that the file is a valid Microsoft Word document

### Unicode Errors
- Use UTF-8 encoding for text files
- Avoid special characters in file paths

## Next Steps

1. **Customize Skills**: Add more technical skills to match your industry
2. **Adjust Weights**: Modify scoring weights in ATSCalculator
3. **Extend Parser**: Add support for additional file formats
4. **Build API**: Create a REST API wrapper for the calculator
5. **Batch Process**: Process multiple resumes at once

## Support

For issues or questions:
1. Check the README.md
2. Review the code documentation
3. Run the test suite: `python tests/test_calculator.py`
4. Check the copilot-instructions.md for development guidelines
