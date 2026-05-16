# ATS Resume Score Calculator

A comprehensive Python application that calculates how well a resume matches a job description using Applicant Tracking System (ATS) scoring principles.

## Features

- **ATS Score Calculation**: Calculate compatibility score between resume and job description (0-100)
- **Keyword Matching**: Extract and match technical and soft skills
- **Multi-format Support**: Parse resumes in TXT, PDF, and DOCX formats
- **Job Matching Analysis**: Compare resume against job requirements
- **Detailed Reports**: Get component scores, matched skills, missing skills, and recommendations
- **Experience Assessment**: Estimate years of experience and job level matching

## Project Structure

```
ATS/
├── src/
│   ├── __init__.py
│   ├── ats_calculator.py       # Main ATS scoring engine
│   ├── keyword_analyzer.py     # Keyword extraction and matching
│   ├── resume_parser.py        # Resume file parsing
│   └── job_matcher.py          # Job matching analysis
├── tests/
│   ├── __init__.py
│   └── test_calculator.py      # Unit tests
├── data/                        # Sample resumes and job descriptions
├── main.py                      # Application entry point
├── requirements.txt             # Project dependencies
└── README.md                    # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Navigate to project directory**:
   ```bash
   cd ATS
   ```

2. **Create virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Interactive Mode

Run the application with the interactive menu:

```bash
python main.py
```

This will open an interactive menu where you can:
1. Calculate ATS Score
2. Perform Job Matching Analysis
3. Exit

### Programmatic Usage

```python
from src.ats_calculator import ATSCalculator

calculator = ATSCalculator()

resume = "Your resume content here..."
job_description = "Job description content here..."

score = calculator.calculate_score(resume, job_description)

print(f"ATS Score: {score['overall_score']}/100")
print(f"Status: {score['status']}")
print(f"Recommendations: {score['recommendations']}")
```

### Calculate Score from Files

```python
from src.resume_parser import ResumeParser
from src.ats_calculator import ATSCalculator

# Parse resume file
parser = ResumeParser("path/to/resume.pdf")
resume_text = parser.parse()

# Read job description
with open("job_description.txt", 'r') as f:
    job_description = f.read()

# Calculate score
calculator = ATSCalculator()
score = calculator.calculate_score(resume_text, job_description)
```

## Scoring Components

The ATS score is calculated based on 5 components:

1. **Keyword Match (40%)**: How well resume keywords match job requirements
   - Technical skills matching
   - Soft skills matching
   - Industry-specific terminology

2. **Formatting (15%)**: Resume structure and presentation
   - Proper sections
   - Use of bullet points
   - Professional layout

3. **Structure (20%)**: Logical organization
   - Clear sections
   - Proper hierarchy
   - Content organization

4. **Content Quality (15%)**: Quality of content
   - Action verbs
   - Quantifiable results
   - Specificity

5. **Readability (10%)**: Text readability metrics
   - Sentence length
   - Vocabulary diversity
   - Overall flow

## Output Example

```
============================================================
  SCORING RESULTS
============================================================

OVERALL ATS SCORE: 82/100
Status: Excellent

Component Scores:
  Keyword Match       [████████████████░░] 85.0
  Formatting         [███████████████░░░] 75.0
  Structure          [████████████████░░] 80.0
  Content Quality    [██████████████░░░░] 70.0
  Readability        [████████████████░░] 80.0

Matched Skills:
  1. Python
  2. Java
  3. Leadership
  4. Aws

Missing Skills:
  1. Docker
  2. Kubernetes
  3. Terraform

Recommendations:
  1. Add Docker and Kubernetes experience
  2. Include more quantifiable achievements
```

## Running Tests

Execute the test suite:

```bash
python tests/test_calculator.py
```

## Supported Resume Formats

- **TXT**: Plain text files
- **PDF**: PDF documents (requires pdfplumber)
- **DOCX**: Microsoft Word documents (requires python-docx)

## Dependencies

Key dependencies:
- `pdfplumber`: PDF parsing
- `python-docx`: DOCX parsing
- `scikit-learn`: Machine learning utilities
- `pytest`: Testing framework

For complete list, see `requirements.txt`.

## Skill Database

The calculator includes databases of:
- **Technical Skills**: 50+ programming languages, frameworks, and tools
- **Soft Skills**: 20+ interpersonal and professional skills

These can be extended by modifying `KeywordAnalyzer._load_technical_skills()` and `_load_soft_skills()`.

## Limitations

- Resume parsing may vary in accuracy depending on format and complexity
- Keyword extraction is based on predefined skill lists
- Some context-specific skills may not be recognized
- Formatting assessment is based on text analysis only

## Future Enhancements

- [ ] Machine learning-based skill detection
- [ ] Resume recommendations engine
- [ ] Batch resume processing
- [ ] Web UI interface
- [ ] REST API
- [ ] Support for more file formats (ODT, RTF)
- [ ] Multi-language support
- [ ] Resume ranking system

## Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write or update tests
5. Submit a pull request

## License

This project is provided as-is for educational and professional use.

## Support

For issues, questions, or suggestions, please open an issue or contact the development team.

## Changelog

### Version 1.0.0 (Initial Release)
- Core ATS score calculation
- Keyword matching
- Resume parsing
- Job matching analysis
- Interactive CLI
- Unit tests
