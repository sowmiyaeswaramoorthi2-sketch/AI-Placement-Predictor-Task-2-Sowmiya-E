import streamlit as st
from placement_predictor import (predict_placement,predict_probability)
from career_recommender import recommend_career
from skill_gap import skill_gap_analysis
import matplotlib.pyplot as plt
from report_generator import generate_report
import pickle
import joblib 

model = joblib.load("models/placement_model.pkl")
scaler = joblib.load("models/scaler.pkl")

st.set_page_config(
    page_title="AI Career Navigator",
    page_icon="🎯",
    layout="wide"
)

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #ffffff;
  
}

/* FORCE ALL TEXT VISIBLE */
* {
    color: #1e3a8a !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #f3f4f6;
}

/* Metric Cards */
div[data-testid="metric-container"] {
    background: white;
    border: 2px solid #2563eb;
    padding: 15px;
    border-radius: 8px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
}

/* Buttons */
.stButton > button {
    background: #38bdf8;
    color: black !important;
    border:none;
    border-radius:12px;
    font-weight:bold;
}

/* Download Button */
.stDownloadButton > button {
    background: #7c3aed;
    color: white !important;
    border:none;
    border-radius:12px;
    font-weight:bold;
}

/* Input Boxes */
.stNumberInput input {
    background-color:white;
    color:black !important;
    border: 2px solid #1e3a8a;
    border-radius: 8px;
}

/* Progress Bar */
.stProgress > div > div > div > div {
    background-color:#06b6d4;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style='text-align:center;
color:#38bdf8;
font-size:50px;'>

🎯 AI Career Navigator

</h1>

<h4 style='text-align:center;
color:white;'>

AI Placement Prediction & Career Guidance System

</h4>
""", unsafe_allow_html=True)

st.write("")
st.write("### Enter Student Details Below")

cgpa = st.number_input(
    "CGPA",
    min_value=0.0,
    max_value=10.0,
    value=7.0
)
projects = st.number_input(
    "Projects",
    min_value=0,
    value=1
)
internships = st.number_input(
    "Internships",
    min_value=0,
    value=0   
)
certifications = st.number_input(
    "Certifications",
    min_value=0,
    value=0
)
aptitude = st.number_input(
    "Aptitude Score",
    min_value=0,
    max_value=100,
    value=50
)
communication = st.number_input(
    "Communication Score",
    min_value=0,
    max_value=100,
    value=50
)

if st.button("Predict Career Outcome"):
    input_data = [[cgpa, projects, internships, certifications, aptitude, communication]]

    input_data = scaler.transform(input_data)

    probability = model.predict_proba(input_data)[0][1]

    percentage = round(probability * 100, 2)

    result = 1 if probability >= 0.5 else 0

    cgpa_norm = cgpa/10
    projects_norm = min(projects/5, 1)
    internships_norm = min(internships/3, 1)
    certifications_norm = min(certifications/5 ,1)
    aptitude_norm = aptitude /100
    communication_norm = communication/100    

    readiness_score=(
        (cgpa_norm*0.25) +
        (projects_norm*0.15) +
        (internships_norm*0.20) +
        (certifications_norm*0.10) +
        (aptitude_norm* 0.15) +
        (communication_norm*0.15)
    )*100
    readiness_score = round(min(readiness_score,100),2)

    career = recommend_career(
        cgpa,
        projects,
        internships,
        certifications,
        aptitude,
        communication,
        readiness_score
    )

    st.markdown("## 📊 Prediction Result")
    if probability >= 0.5:
       st.success("✔️ Student is Likely to be Placed")
    else:
       st.error("❌ Student is Less Likely to be placed")

    st.markdown("##📊 Dashboard Metrices")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(
            label = "Placement Probability",
            value = f"{percentage}%"
        )
    with col2:
        st.metric(
            label = "Readiness Score",
            value=f"{readiness_score}%"
        )
    with col3:
        st.metric(
            label = "Recommended Career",
            value=career
        )
    st.write("📊 Placement Probability")
    st.progress(int(percentage))
    st.write("🎯 Readiness Score")
    st.progress(int(readiness_score))

    st.markdown("## 👝 career Recommendation")
    st.write(f" Recommended carrer: {career}")
   
   
    
    skill_gaps = skill_gap_analysis(
        cgpa,
        projects,
        internships,
        certifications,
        aptitude,
        communication,
    )
    
    
    st.markdown("## 📌 Skill Gap Analysis")
    for gap in skill_gaps:
        st.warning(gap)
   
    st.markdown("## 📊 Skill Profile")
    skills= [
        "CGPA",
        "Projects",
        "Internships",
        "Certifications",
        "Aptitude",
        "Communication"
    ]
    scores = [
        cgpa*10,
        min(projects*20,100),
        min(internships*33.3,100),
        min(certifications*20,100),
        aptitude,
        communication,
    ]
    report_file = generate_report(
        percentage,
        readiness_score,
        career,
        skill_gaps
        
    )

    fig,ax = plt.subplots(
        figsize=(8,4)
    )
    ax.barh(skills, scores)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Score")
    ax.set_title("Student Skill Profile")

    st.pyplot(fig)
    st.markdown("## 📁 Download Report")
    with open(report_file, "rb") as pdf_file:
        st.download_button(
            label= "📁 Download PDF Report",
            data=pdf_file,
    file_name ="placement_report.pdf",
    mime= "application/pdf"    
        )
