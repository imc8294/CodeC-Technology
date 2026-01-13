
# Automated Resume Parser

## Description
This project extracts useful information from resumes (PDF files) such as:
- Candidate Name
- Skills
- Education

The extracted data is stored in a PostgreSQL database and can be searched later.

## Tech Stack
- Python
- Flask
- spaCy (NLP)
- PDFPlumber
- PostgreSQL

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 2. Create Database
```sql
CREATE DATABASE resume_db;

CREATE TABLE candidates (
    id SERIAL PRIMARY KEY,
    name TEXT,
    skills TEXT,
    education TEXT
);
```

### 3. Run the App
```bash
python app.py
```

### 4. API Usage
Use POST `/upload` with form-data:
- key: resume
- value: PDF file

## Output
The API returns extracted resume details in JSON format and stores them in the database.
