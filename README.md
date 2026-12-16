# SkillMatch: Resume–Job Match Checker

#### Description:

SkillMatch is a web app built with Python and Flask. You paste a job description and your CV. The app shows how well your skills match the job.

It is meant for students and job seekers. It helps you see which skills a job asks for that your CV does not mention.

## Features

- Match score as a percentage
- Matching skills
- Missing skills
- All skills found in your CV and in the job description
- Layout that works on desktop and phone

## How it works

1. The app loads a list of skills from `skills.csv`.
2. It converts both texts to lowercase.
3. It searches each text for every skill, using regular expressions.
4. It compares the two results using sets.

The score is:

    matching skills / job skills × 100

The result is rounded to a whole number. If no listed skills are found in the job description, the score is 0.

## Project files

| File | Purpose |
|---|---|
| `app.py` | Flask routes for the form and the report |
| `generate_report.py` | Loads skills, extracts them and calculates the results |
| `skills.csv` | The list of skills the app looks for |
| `templates/index.html` | Input form |
| `templates/report.html` | Results page |
| `static/style.css` | Styling |
| `requirements.txt` | Python packages |

## How to run

    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000 in your browser.

## Design choices

**Skills in a CSV file.** You can add a skill without changing the code.

**Whole-word matching.** A simple text search would find "java" inside "javascript". The regular expression prevents this. It also handles names like "c++", "c#" and ".net".

**Sets for comparison.** Finding matching and missing skills becomes short and clear.

## Limitations

- It only finds skills listed in `skills.csv`.
- It does not understand other spellings. For example, "HTML5" does not count as "html".
- It reads pasted text only, not PDF or Word files.
- A score is a rough guide. It does not judge experience or skill level.

## Future improvements

- Upload a CV as a PDF
- Recognize other names for the same skill
- Suggest how to learn missing skills

## Credits

The HTML templates, CSS styling and this README were drafted with help from Claude, an AI assistant by Anthropic.
