import PyPDF2
import docx
import re

COMMON_SKILLS = [
    "python", "sql", "power bi", "tableau", "excel",
    "machine learning", "ai", "data analysis",
    "java", "aws", "azure", "docker", "kubernetes"
]

def extract_text(file):
    text = ""

    if file.filename.endswith(".pdf"):
        pdf = PyPDF2.PdfReader(file.file)
        for page in pdf.pages:
            text += page.extract_text() or ""

    elif file.filename.endswith(".docx"):
        doc = docx.Document(file.file)
        for para in doc.paragraphs:
            text += para.text + "\n"

    return text.lower()


def extract_skills(text):
    found_skills = []
    for skill in COMMON_SKILLS:
        if skill in text:
            found_skills.append(skill)
    return list(set(found_skills))


def extract_experience(text):
    match = re.search(r'(\d+)\s+years', text)
    return int(match.group(1)) if match else 0


def parse_resume(file):
    text = extract_text(file)

    if not text:
        return None

    skills = extract_skills(text)
    experience = extract_experience(text)

    return {
        "text": text,
        "skills": skills,
        "experience": experience
    }
