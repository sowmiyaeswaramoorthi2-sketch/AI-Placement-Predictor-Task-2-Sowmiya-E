def recommend_career(cgpa, projects, internships, certifications, aptitude, communication,readiness_score):
    score = (
        (readiness_score/100)* 0.45+
        (cgpa / 10)*0.12+
        (projects / 5)*0.10 +
        (internships / 3)*0.10 +
        (certifications / 5)*0.08 +
        (aptitude / 100)*0.10+
        (communication /100)* 0.05
    )*100

    if score>= 85:
        return "AI/ML Engineer"
    elif score >=75:
        return "Data Scientist"
    elif score>=65:
        return "Software Developer"
    elif score>= 55:
        return "Web Developer"
    elif score>= 45:
        return "Data Analyst"
    else:
        return "Improve Skills (Beginner Level)"
    