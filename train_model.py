import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib
import os
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import f1_score




# Load dataset
data = pd.read_csv("dataset.csv")

# Clean column names
data.columns = data.columns.str.strip()

# Features (Inputs)
X = data[
    [
        "CGPA",
        "Projects",
        "Internships",
        "Certifications",
        "Aptitude",
        "Communication"
    ]
]

# Target (Output)
y = data["Placed"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Scale data
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train_scaled, y_train)
predictions= model.predict(X_test)
accuracy = accuracy_score(y_test,predictions)
f1 = f1_score(y_test,predictions)
cm = confusion_matrix(y_test,predictions)

print("Accuracy:", accuracy)
print("F1 Score:",f1)
print("Confusion Matrix:")
print(cm)

# Create folder if not exists
os.makedirs("models", exist_ok=True)

# Save model and scaler
joblib.dump(model, "models/placement_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("✅ Model and Scaler trained & saved successfully!")