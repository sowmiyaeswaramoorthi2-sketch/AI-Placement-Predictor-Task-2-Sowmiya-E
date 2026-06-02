def skill_gap_analysis(cgpa,projects,internships, certifications, apptitude, communication):
    gaps=[]
    if cgpa<7:
        gaps.append("Improve Academic Performance(CGPA below 7)")
    if projects<3:
        gaps.append("Build more Projects (Minimum 3 recommended)")
    if internships ==0:
        gaps.append("Do at least 1 Internship")
    if certifications<2:
        gaps.append("Complete Technical Certifications (Python,ML,etc.)")
    if apptitude<60:
        gaps.append("Improve Aptitude & Logical Reasoning")
    if communication<60:
        gaps.append("Improve Communication Skills")
    if len(gaps) ==0:
        gaps.append("Excellent Profile - No Major Skills Gaps")
    return gaps