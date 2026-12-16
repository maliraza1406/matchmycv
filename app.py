from flask import Flask, render_template, request
from generate_report import generate_report

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
    
@app.route("/report", methods=["POST"])    
def report():
    job_txt = request.form.get("job")
    cv_txt =request.form.get("cv")
    
    cv_skills, job_skills, score, matching, missing = generate_report(cv_txt, job_txt)
    return render_template("report.html",cv_skills=cv_skills, job_skills=job_skills, score=score, matching=matching, missing=missing)

if __name__ == "__main__":
    app.run(debug=False)