#!/usr/bin/env python3
"""
Entry point for running the Resume-Job Matcher web application
"""

import os
import sys
from app import create_app


def main():
    """Run the Flask application"""
    # Create app
    app = create_app()
    
    # Configuration
    debug = os.environ.get('FLASK_ENV') == 'development'
    host = os.environ.get('FLASK_HOST', '0.0.0.0')
    port = int(os.environ.get('FLASK_PORT', 5000))
    
    print("\n" + "="*60)
    print("  RESUME-JOB MATCHER - Web Application")
    print("="*60)
    print(f"\nStarting application...")
    print(f"  Host: {host}")
    print(f"  Port: {port}")
    print(f"  Debug: {debug}")
    print(f"\n  Open your browser and navigate to:")
    print(f"  http://localhost:{port}")
    print("\n" + "="*60 + "\n")
    
    # Run app
    app.run(debug=debug, host=host, port=port)


if __name__ == '__main__':
    main()
