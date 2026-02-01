import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

# --- CSV path ---
csv_path = "Student_Performance.csv"
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"{csv_path} not found! Put your CSV in the project folder.")

# --- Load CSV ---
df = pd.read_csv(csv_path)
print("Columns in CSV:", df.columns)

# --- Map columns ---
df['study_hours'] = df['StudyTimeWeekly']

# Convert absences to attendance %
df['attendance'] = 100 - (df['Absences'] / (df['Absences'].max() + 1) * 100)

# Final score (GPA)
df['final_score'] = df['GPA']

# Keep only needed columns
df = df[['study_hours', 'attendance', 'final_score']]

# Drop missing values
df = df.dropna(subset=['study_hours', 'attendance', 'final_score'])

# Optional: remove outliers
df = df[df['study_hours'] >= 0]
df = df[df['attendance'].between(0, 100)]

# --- Train model ---
X = df[['study_hours', 'attendance']]
y = df['final_score']

model = LinearRegression()
model.fit(X, y)

# Print coefficients for inspection
print("Model coefficients:", model.coef_)
print("Model intercept:", model.intercept_)

# --- Save model ---
joblib.dump(model, 'student_model.pkl')
print("✅ Model trained and saved as student_model.pkl")
