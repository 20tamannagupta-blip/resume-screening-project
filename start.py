#!/usr/bin/env python3
"""Quick test script for Resume Matcher"""

if __name__ == '__main__':
    import sys
    import os
    
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    print("=" * 70)
    print("RESUME-JOB MATCHER - TEST & RUN")
    print("=" * 70)
    
    # Run the application
    from run_app import main
    main()
