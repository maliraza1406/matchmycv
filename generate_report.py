import csv
import re
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def generate_report(cv_txt, job_txt):
    load_skills = load_skills_func()

    cv_txt = cv_txt.lower().strip()
    job_txt = job_txt.lower().strip()
    
    cv_skills = extract_skills(cv_txt, load_skills)
    job_skills = extract_skills(job_txt, load_skills)

    # -----------------Score---------------
    score = match_score(cv_skills, job_skills)
    
    # -----------------Matching-Skills---------------
    matching = matching_skills(cv_skills, job_skills)
                
    # -----------------Missing-skills---------------
    missing = missing_skills(cv_skills, job_skills)
        
    return cv_skills, job_skills, score, matching, missing

# Load Skills from CSV
def load_skills_func():
    skills = []

    try:
        with open(os.path.join(BASE_DIR, "skills.csv")) as file:
            reader = csv.DictReader(file)
            for read in reader:
                skills.append(read["skill"].lower().strip())

        return skills

    except FileNotFoundError:
        sys.exit("CSV File Not Found")

# Extract Skills from CSV
def extract_skills(txt, skills):
    found_skills = []

    for skill in skills:
        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"
        match = re.search(pattern , txt)
        if match:
            found_skills.append(skill)

    return found_skills

# Match Score
def match_score(cv_skills, job_skills):
    if not job_skills:
        return 0

    matched = set(cv_skills) & set(job_skills)
    score = round((len(matched) / len(job_skills)) * 100)
    return score

# Matching Skills
def matching_skills(cv_skills, job_skills):

    matching = set(cv_skills) & set(job_skills)

    return sorted(matching)

# Missing Skills
def missing_skills(cv_skills, job_skills):

    missing = set(job_skills) - set(cv_skills)
    return sorted(missing)
