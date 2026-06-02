# 🎯 AI Career Navigator - Placement Prediction System

## 📌 Project Overview

AI Career Navigator is a Machine Learning based Placement Prediction and Career Guidance System developed using Python and Streamlit.

The system uses a Classification Algorithm to predict whether a student is likely to be placed based on academic and skill-related factors. It also provides career recommendations, skill gap analysis, readiness scores, and downloadable reports.

This project demonstrates the concepts of Data Classification using Artificial Intelligence and Supervised Machine Learning.

---

## 🎯 Objectives

- Predict student placement status
- Calculate placement probability
- Recommend suitable career paths
- Analyze skill gaps
- Generate downloadable reports
- Visualize student skill profiles

---

## 🧠 AI & Machine Learning Concepts Used

- Supervised Learning
- Classification
- Data Preprocessing
- Feature Scaling
- Model Training
- Model Evaluation
- Prediction System

---

## 📊 Dataset Features

The model uses the following input parameters:

- CGPA
- Projects
- Internships
- Certifications
- Aptitude Score
- Communication Score

Target Variable:

- Placed (1)
- Not Placed (0)

---

## ⚙️ Machine Learning Workflow

1. Load Dataset
2. Data Cleaning
3. Train-Test Split
4. Feature Scaling using StandardScaler
5. Train Random Forest Classifier
6. Evaluate Model Performance
7. Save Model and Scaler
8. Deploy using Streamlit

---

## 📈 Model Evaluation Metrics

The model is evaluated using:

- Accuracy Score
- F1 Score
- Confusion Matrix

These metrics help measure classification performance and prediction quality.

---

## 💻 Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-Learn
- Matplotlib
- Joblib

---

## 📂 Project Structure

```text
AI_Career_Navigator/
│
├── app.py
├── train_model.py
├── dataset.csv
├── placement_predictor.py
├── career_recommender.py
├── skill_gap.py
├── report_generator.py
├── requirements.txt
│
├── models/
│   ├── placement_model.pkl
│   └── scaler.pkl
```

## 🚀 How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train the Model

```bash
python train_model.py
```

### Run the Application

```bash
streamlit run app.py
```

---

## 📊 Application Outputs

- Placement Prediction
- Placement Probability
- Readiness Score
- Career Recommendation
- Skill Gap Analysis
- Skill Visualization Dashboard
- Downloadable PDF Report

---

## 🔮 Future Enhancements

- Deep Learning Models
- Resume Analysis
- Interview Preparation Module
- Real-Time Job Recommendations
- Cloud Deployment

---

## 👨‍💻 Developed By

Sowmiya E

B.Tech Artificial Intelligence and Data Science

Machine Learning Internship Project
