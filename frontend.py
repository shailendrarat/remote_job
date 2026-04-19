import streamlit as st
import requests

# ⚠️ MUST be first Streamlit command
st.set_page_config(
    page_title="🌍 Remote Job Finder",
    layout="wide"
)

st.title("🌍 Remote Job Finder")

# -----------------------------
# INPUT SECTION
# -----------------------------
skills = st.text_input(
    "Enter Skills (comma separated)",
    "IICS"
)

experience = st.number_input(
    "Experience (years)",
    min_value=0,
    max_value=30,
    value=2
)

min_score = st.slider(
    "Minimum Match Score",
    0,
    40,
    25
)
st.write(
   f" Reduce min score if you see job count but no jobs in listing"
)
# -----------------------------
# SEARCH BUTTON
# -----------------------------
if st.button("Search Jobs 🚀"):

    if not skills:
        st.warning("Please enter skills")
    else:
        try:
            url = (
                f"https://remote-job-1yxj.onrender.com/search-jobs/"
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

                        # Filter by score
                        if job.get("score", 0) < min_score:
                            continue

                        # AI recommendation tag
                        if i < 3:
                            st.markdown("🔥 **AI Recommended**")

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
