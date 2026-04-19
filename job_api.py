import requests
import os

# API_KEY = os.getenv("RAPIDAPI_KEY")
API_KEY = "ead7674359msh186b7e4246f9873p1ebc89jsn28500ddc1cf5"

def fetch_jobs(skills, experience=0):

    url = "https://jsearch.p.rapidapi.com/search"

    # 🔹 Build query
    query = " ".join(skills) + " remote"
    print("👉 RAW SKILLS:", skills)

    # 🔥 Experience-based query improvement
    if experience >= 5:
        query += " senior"
    elif experience >= 2:
        query += " mid level"
    else:
        query += " fresher junior"

    querystring = {
        "query": query,
        "page": "1",
        "num_pages": "15",   # ~50 jobs
        "date_posted": "week",
        "remote_jobs_only": "true"
    }

    headers = {
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring)

    print("👉 STATUS CODE:", response.status_code)
    print("👉 RAW RESPONSE:", response.text[:800])

    try:
        data = response.json()
        jobs = data.get("data", [])

        print(f"👉 TOTAL JOBS FROM API: {len(jobs)}")

        # 🔥 STRICT REMOTE FILTER (VERY IMPORTANT)
        remote_jobs = []

        for job in jobs:
            location = str(job.get("job_city") or "").lower()
            description = str(job.get("job_description") or "").lower()
            job_type = str(job.get("job_employment_type") or "").lower()

            if (
                "remote" in location
                or "remote" in description
                or "remote" in job_type
            ):
                remote_jobs.append(job)

        print(f"✅ FILTERED REMOTE JOBS: {len(remote_jobs)}")

        return remote_jobs

    except Exception as e:
        print("❌ API Error:", response.text)
        return []
