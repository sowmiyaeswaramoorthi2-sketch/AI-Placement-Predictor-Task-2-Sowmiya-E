import joblib
model= joblib.load("models/placement_model.pkl")

def predict_placement(
        cgpa,
        projects,
        internships,
        certifications,
        aptitude,
        communication
):
    prediction = model.predict(
        [[
            cgpa,
            projects,
            internships,
            certifications,
            aptitude,
            communication
        ]]
    )
    return prediction[0]

def predict_probability(
    cgpa,
    projects,
    internships,
    certifications,
    aptitude,
    communication        
):
    probability = model.predict_proba(
        [[
            cgpa,
            projects,
            internships,
            certifications,
            aptitude,
            communication
        ]]
    )
    return probability[0][1]
