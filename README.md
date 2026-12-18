# Placement ZTCG Internship - Week 1 Task 1

## What I Built
1. Secure GitHub repo with .gitignore to block .env / .pem files
2. Gitleaks config to scan secrets before push
3. SECURITY.md with vulnerability reporting process
4. Python log generator that creates 50 synthetic security logs

## How I Verified
- Added a fake AWS key in a test file, Gitleaks detected it
- Ran log_generator.py and checked synthetic_logs.txt
- Confirmed .env file is ignored by git
