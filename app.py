
from flask import Flask, request, jsonify
import os
import pdfplumber
import spacy
import psycopg2

app = Flask(__name__)

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Database connection
conn = psycopg2.connect(
    host="localhost",
    database="resume_db",
    user="postgres",
    password="postgres"
)
cursor = conn.cursor()

def extract_text_from_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def parse_resume(text):
    doc = nlp(text)

    name = ""
    skills = []
    education = []

    for ent in doc.ents:
        if ent.label_ == "PERSON" and not name:
            name = ent.text

    skill_keywords = ["python", "java", "sql", "django", "flask", "machine learning"]
    for token in doc:
        if token.text.lower() in skill_keywords:
            skills.append(token.text)

    edu_keywords = ["b.tech", "m.tech", "bachelor", "master", "degree"]
    for line in text.lower().split("\n"):
        if any(k in line for k in edu_keywords):
            education.append(line.strip())

    return name, list(set(skills)), education

@app.route("/upload", methods=["POST"])
def upload_resume():
    file = request.files["resume"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    text = extract_text_from_pdf(path)
    name, skills, education = parse_resume(text)

    cursor.execute(
        "INSERT INTO candidates (name, skills, education) VALUES (%s, %s, %s)",
        (name, ", ".join(skills), "; ".join(education))
    )
    conn.commit()

    return jsonify({
        "name": name,
        "skills": skills,
        "education": education
    })

if __name__ == "__main__":
    app.run(debug=True)
