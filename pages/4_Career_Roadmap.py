import streamlit as st

st.title("🛣️ Career Roadmap")

career = st.selectbox(
    "Select Career",
    [
        "AI/ML Engineer",
        "Data Scientist",
        "Software Developer",
        "Web Developer",
        "Data Analyst",
        "Cloud Enginner",
        "Cybersecurity Analyst"
    ]
)

if career == "AI/ML Engineer":

    st.markdown("""
    ### 🎯 AI/ML Engineer Roadmap

    1. Learn Python
    2. Learn Statistics
    3. Learn Machine Learning
    4. Learn Deep Learning
    5. Build AI Projects
    6. Complete Internship
    7. Placement Ready
    """)

elif career == "Data Scientist":

    st.markdown("""
    ### 🎯 Data Scientist Roadmap

    1. Learn Python
    2. Learn Statistics
    3. Learn Pandas & NumPy
    4. Learn SQL
    5. Build Data Projects
    6. Internship
    7. Placement Ready
    """)

elif career == "Software Developer":

    st.markdown("""
    ### 🎯 Software Developer Roadmap

    1. Learn Python/Java
    2. Learn DSA
    3. Learn OOP
    4. Build Projects
    5. Practice Coding
    6. Internship
    7. Placement Ready
    """)

elif career == "Web Developer":

    st.markdown("""
    ### 🎯 Web Developer Roadmap

    1. HTML
    2. CSS
    3. JavaScript
    4. React
    5. Full Stack Project
    6. Internship
    7. Placement Ready
    """)

elif career == "Cloud Engineer":

    st.markdown("""
    ### ☁️ Cloud Engineer Roadmap

    1. Learn Computer Networks
    2. Learn Linux Fundamentals
    3. Learn AWS Cloud Basics
    4. Learn Azure or Google Cloud
    5. Learn Docker & Kubernetes
    6. Build Cloud Projects
    7. Complete Cloud Internship
    8. Placement Ready
    """)

elif career == "Cybersecurity Analyst":

    st.markdown("""
    ### 🔒 Cybersecurity Analyst Roadmap

    1. Learn Computer Networks
    2. Learn Linux
    3. Learn Cybersecurity Fundamentals
    4. Learn Ethical Hacking
    5. Learn Network Security
    6. Practice on TryHackMe / Hack The Box
    7. Complete Security Internship
    8. Placement Ready
    """)

else:

    st.markdown("""
    ### 🎯 Data Analyst Roadmap

    1. Excel
    2. SQL
    3. Power BI
    4. Python
    5. Analytics Projects
    6. Internship
    7. Placement Ready
    """)