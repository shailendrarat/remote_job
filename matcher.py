def calculate_score(job, resume_data):

    score = 0

    # 🔹 Skill match
    job_title = (job.get("job_title") or "").lower()
    skill_matches = sum(1 for s in resume_data["skills"] if s in job_title)
    score += skill_matches * 10

    # 🔹 Experience match
    user_exp = resume_data.get("experience", 0)

    if user_exp >= 3:
        score += 20
    else:
        score += 10

    # 🔹 Remote bonus
    if job.get("job_is_remote"):
        score += 15

    # 🔹 Rating bonus
    rating = job.get("employer_rating") or 0
    score += min(rating * 2, 10)

    return score


# ⭐ IMPORTANT: THIS FUNCTION MUST EXIST
def rank_jobs(jobs, resume_data):

    for job in jobs:
        job["match_score"] = calculate_score(job, resume_data)

    return sorted(jobs, key=lambda x: x["match_score"], reverse=True)
