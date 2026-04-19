from fastapi import FastAPI, Query
from job_api import fetch_jobs
from matcher import rank_jobs

app = FastAPI()

@app.get("/search-jobs/")
def search_jobs(
    skills: str = Query(...),
    experience: int = 0
):

    skill_list = [s.strip().lower() for s in skills.split(",")]

    resume_data = {
        "skills": skill_list,
        "experience": experience
    }

    # 🔹 Fetch jobs (no country now)
    jobs = fetch_jobs(skill_list, experience)

    if not jobs:
        return {"jobs": []}

    ranked_jobs = rank_jobs(jobs, resume_data)

    results = []

    for job in ranked_jobs:
        results.append({
            "title": job.get("job_title"),
            "company": job.get("employer_name"),
            "location": job.get("job_city"),
            "salary": job.get("job_salary"),
            "score": job.get("match_score"),
            "apply_link": job.get("job_apply_link"),
            "rating": job.get("employer_rating"),
        })

    return {"jobs": results}
