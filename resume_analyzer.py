import re

SKILL_KEYWORDS = {
    "Technical Skills": [
        "python", "sql", "excel", "power bi", "tableau",
        "data analysis", "data visualization", "reporting",
        "analytics", "dashboard", "database"
    ],
    "Healthcare Skills": [
        "healthcare", "hipaa", "medical records", "patient data",
        "compliance", "health information management"
    ],
    "Business Skills": [
        "customer service", "leadership", "communication",
        "problem solving", "project management", "teamwork"
    ]
}

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text

def find_keywords(text, keywords):
    found = []
    for keyword in keywords:
        if keyword in text:
            found.append(keyword)
    return found

def analyze_resume(resume, job_description):
    resume = clean_text(resume)
    job_description = clean_text(job_description)

    total_required = []
    matched = []
    missing = []

    for category, keywords in SKILL_KEYWORDS.items():
        for keyword in keywords:
            if keyword in job_description:
                total_required.append(keyword)

                if keyword in resume:
                    matched.append(keyword)
                else:
                    missing.append(keyword)

    if total_required:
        score = round((len(matched) / len(total_required)) * 100)
    else:
        score = 0

    return score, matched, missing


resume_text = input("Paste your resume text: ")
job_text = input("Paste the job description: ")

score, matched, missing = analyze_resume(resume_text, job_text)

print("\nResume Analyzer Report")
print("----------------------")
print(f"Match Score: {score}%")

print("\nMatched Keywords:")
if matched:
    for word in matched:
        print("-", word)
else:
    print("No matching keywords found.")

print("\nMissing Keywords:")
if missing:
    for word in missing:
        print("-", word)
else:
    print("No missing keywords found.")

print("\nRecommendation:")
if score >= 80:
    print("Strong match. Your resume aligns well with this job.")
elif score >= 50:
    print("Moderate match. Add more relevant skills from the job description.")
else:
    print("Low match. Consider tailoring your resume more closely to this role.")
