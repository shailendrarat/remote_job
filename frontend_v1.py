import streamlit as st
import requests

st.markdown("""
<style>

/* Background */
body {
    background-color: #f3f2ef;
}

/* App container */
.block-container {
    padding-left: 8%;
    padding-right: 8%;
    padding-top: 20px;
}

/* Header */
.header {
    background-color: white;
    padding: 12px 20px;
    border-radius: 10px;
    border: 1px solid #ddd;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}

/* Logo */
.logo {
    color: #0a66c2;
    font-size: 24px;
    font-weight: bold;
}

/* Job Card */
.job-card {
    background: white;
    padding: 18px;
    border-radius: 10px;
    border: 1px solid #e0e0e0;
    margin-bottom: 12px;
    transition: 0.2s;
}

.job-card:hover {
    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
}

/* Job title */
.title {
    font-size: 18px;
    font-weight: 600;
    color: #0a66c2;
}

/* Meta text */
.meta {
    font-size: 13px;
    color: #666;
}

/* Apply button */
.apply {
    background-color: #0a66c2;
    color: white;
    padding: 8px 14px;
    border-radius: 20px;
    text-decoration: none;
    font-size: 13px;
}

.apply:hover {
    background-color: #004182;
}

</style>
""", unsafe_allow_html=True)
##########
st.markdown("""
<div class="header">
    <div class="logo">LinkedAI Jobs</div>
    <div>🔍 AI-Powered Job Finder</div>
</div>
""", unsafe_allow_html=True)
########
col1, col2 = st.columns([1, 3])
#####
with col1:

    st.markdown("### 👤 Profile")

    skills_input = st.text_input(
        "Skills",
        placeholder="Python, SQL, AWS"
    )

    experience = st.number_input(
        "Experience (Years)",
        0, 30, 2
    )

    min_score = st.slider(
        "Min Match Score",
        0, 100, 50
    )

    job_type = st.selectbox(
        "Job Type",
        ["Remote", "Full-time", "Contract"]
    )
############
with col2:

    st.markdown("### 💼 Job Feed")

    if st.button("Find Jobs 🚀"):

        response = requests.post(
            "http://127.0.0.1:8000/search-jobs/",
            json={
                "skills": [s.strip() for s in skills_input.split(",")],
                "experience": experience,
                "job_type": job_type
            }
        )

        data = response.json()
        jobs = data.get("jobs", [])

        for job in jobs:

            if job["score"] < min_score:
                continue

            st.markdown(f"""
            <div class="job-card">

                <div class="title">{job['title']}</div>

                <div class="meta">🏢 {job['company']}</div>
                <div class="meta">📍 {job['location']} | 💰 {job['salary']}</div>
                <div class="meta">⭐ Match Score: {job['score']}/100</div>

                <p style="font-size:13px; color:#333;">
                    {job['description']}
                </p>

                <a href="{job['apply_link']}" target="_blank" class="apply">
                    Apply Now
                </a>

            </div>
            """, unsafe_allow_html=True)
#########
st.set_page_config(
    page_title="Remote Job Finder",
    layout="wide"
)

skills = st.text_input("Enter Skills (comma separated)", "python, sql, ai")
experience = st.number_input("Experience (in years)", min_value=0, max_value=30, value=2)

if st.button("Search Jobs"):

    if not skills:
        st.warning("Please enter skills")
    else:
        try:
            url = (
                f"http://127.0.0.1:8000/search-jobs/"
                f"?skills={skills}&experience={experience}"
            )

            response = requests.get(url)

            if response.status_code != 200:
                st.error("API Error")
            else:
                data = response.json()
                jobs = data.get("jobs", [])

                if not jobs:
                    st.warning("No jobs found")
                else:
                    st.success(f"Found {len(jobs)} jobs")

                    for i, job in enumerate(jobs):

                        if i < 3:
                            st.success("🔥 AI Recommended")

                        st.subheader(job.get("title", "N/A"))

                        st.write(
                            f"🏢 {job.get('company', 'N/A')} | "
                            f"📍 {job.get('location', 'N/A')} | "
                            f"💰 {job.get('salary', 'N/A')} | "
                            f"⭐ Score: {job.get('score', 0)}"
                        )

                        if job.get("apply_link"):
                            st.link_button("🚀 Apply Now", job.get("apply_link"))

                        st.markdown("---")

        except Exception as e:
            st.error(f"Error: {e}")
