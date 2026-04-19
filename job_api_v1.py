import requests
import os

#API_KEY = os.getenv("RAPIDAPI_KEY")
API_KEY = "ead7674359msh186b7e4246f9873p1ebc89jsn28500ddc1cf5"
def fetch_jobs(skills, experience=0):

    url = "https://jsearch.p.rapidapi.com/search"

    query = " ".join(skills)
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
        "num_pages": "5",
        "date_posted": "week",   # last 7 days
        "remote_jobs_only": "true"
    }

    headers = {
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring)
    print("👉 STATUS CODE:", response.status_code)
    print("👉 RAW RESPONSE:", response.text[:800])  # IMPORTANT
    try:
        data = response.json()
        return data.get("data", [])
    except:
        print("API Error:", response.text)
        return []
