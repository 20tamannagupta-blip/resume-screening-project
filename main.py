#!/usr/bin/env python3
"""
ATS Resume Score Calculator
Main entry point for the application
"""

import sys
from pathlib import Path
from src.ats_calculator import ATSCalculator
from src.resume_parser import ResumeParser
from src.job_matcher import JobMatcher


def print_banner():
    """Print application banner"""
    print("\n" + "="*60)
    print("  ATS RESUME SCORE CALCULATOR")
    print("="*60 + "\n")


def get_file_content(prompt: str) -> str:
    """Get content from file or user input"""
    print(f"\n{prompt}")
    print("Options:")
    print("1. Enter file path")
    print("2. Paste content directly")
    
    choice = input("Choose option (1 or 2): ").strip()
    
    if choice == "1":
        file_path = input("Enter file path: ").strip()
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except FileNotFoundError:
            print(f"Error: File not found - {file_path}")
            return ""
    else:
        print("Paste content (press Enter twice when done):")
        lines = []
        empty_lines = 0
        while True:
            line = input()
            if line == "":
                empty_lines += 1
                if empty_lines >= 2:
                    break
            else:
                empty_lines = 0
            lines.append(line)
        return "\n".join(lines)


def display_score_results(score_data: dict):
    """Display scoring results in formatted output"""
    print("\n" + "="*60)
    print("  SCORING RESULTS")
    print("="*60)
    
    # Overall Score
    print(f"\nOVERALL ATS SCORE: {score_data['overall_score']}/100")
    print(f"Status: {score_data['status']}")
    
    # Component Scores
    print("\nComponent Scores:")
    print("-" * 40)
    components = score_data['component_scores']
    for component, value in components.items():
        bar = "█" * int(value / 5) + "░" * (20 - int(value / 5))
        print(f"  {component.replace('_', ' ').title():20} [{bar}] {value:.1f}")
    
    # Matched Skills
    print("\nMatched Skills:")
    print("-" * 40)
    matched_skills = score_data['details']['matched_skills']
    if matched_skills:
        for i, skill in enumerate(matched_skills, 1):
            print(f"  {i}. {skill.title()}")
    else:
        print("  No matched skills found")
    
    # Missing Skills
    print("\nMissing Skills:")
    print("-" * 40)
    missing_skills = score_data['details']['missing_skills']
    if missing_skills:
        for i, skill in enumerate(missing_skills[:10], 1):  # Show top 10
            print(f"  {i}. {skill.title()}")
        if len(missing_skills) > 10:
            print(f"  ... and {len(missing_skills) - 10} more")
    else:
        print("  No missing skills - Great match!")
    
    # Recommendations
    print("\nRecommendations:")
    print("-" * 40)
    for i, rec in enumerate(score_data['recommendations'], 1):
        print(f"  {i}. {rec}")
    
    print("\n" + "="*60 + "\n")


def display_job_match_results(match_data: dict):
    """Display job matching results"""
    print("\n" + "="*60)
    print("  JOB MATCHING RESULTS")
    print("="*60)
    
    print(f"\nOverall Match: {match_data['overall_match_percentage']}%")
    
    # Technical Skills
    print("\nTechnical Skills Match:")
    tech = match_data['technical_skill_match']
    print(f"  Match Percentage: {tech['match_percentage']}%")
    print(f"  Matched: {len(tech['matched'])} skills")
    print(f"  Missing: {len(tech['missing'])} skills")
    
    if tech['missing']:
        print(f"  Missing skills: {', '.join(tech['missing'][:5])}")
        if len(tech['missing']) > 5:
            print(f"    ... and {len(tech['missing']) - 5} more")
    
    # Soft Skills
    print("\nSoft Skills Match:")
    soft = match_data['soft_skill_match']
    print(f"  Match Percentage: {soft['match_percentage']}%")
    print(f"  Matched: {len(soft['matched'])} skills")
    
    # Job Level
    print("\nJob Level Assessment:")
    level = match_data['job_level_assessment']
    print(f"  Job Level: {level['job_level'].title()}")
    print(f"  Resume Level: {level['resume_level'].title()}")
    print(f"  Status: {level['recommendation']}")
    
    # Experience
    exp = match_data['experience_match']
    print(f"\nExperience: {exp['estimated_years']} years")
    
    print("\n" + "="*60 + "\n")


def main_menu():
    """Display main menu and handle user choice"""
    print_banner()
    
    while True:
        print("Main Menu:")
        print("1. Calculate ATS Score")
        print("2. Job Matching Analysis")
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            ats_score_workflow()
        elif choice == "2":
            job_matching_workflow()
        elif choice == "3":
            print("\nThank you for using ATS Resume Score Calculator!")
            break
        else:
            print("Invalid option. Please try again.")


def ats_score_workflow():
    """Workflow for ATS score calculation"""
    print("\n" + "-"*60)
    print("ATS SCORE CALCULATION")
    print("-"*60)
    
    # Get resume content
    resume_content = get_file_content("RESUME CONTENT")
    if not resume_content:
        print("No resume content provided.")
        return
    
    # Get job description
    job_content = get_file_content("JOB DESCRIPTION")
    if not job_content:
        print("No job description provided.")
        return
    
    # Calculate score
    print("\nCalculating ATS score...")
    calculator = ATSCalculator()
    score_data = calculator.calculate_score(resume_content, job_content)
    
    # Display results
    display_score_results(score_data)


def job_matching_workflow():
    """Workflow for job matching analysis"""
    print("\n" + "-"*60)
    print("JOB MATCHING ANALYSIS")
    print("-"*60)
    
    # Get resume content
    resume_content = get_file_content("RESUME CONTENT")
    if not resume_content:
        print("No resume content provided.")
        return
    
    # Get job description
    job_content = get_file_content("JOB DESCRIPTION")
    if not job_content:
        print("No job description provided.")
        return
    
    # Perform matching
    print("\nAnalyzing job match...")
    matcher = JobMatcher()
    match_data = matcher.match_resume_to_job(resume_content, job_content)
    
    # Display results
    display_job_match_results(match_data)


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {str(e)}")
        sys.exit(1)
