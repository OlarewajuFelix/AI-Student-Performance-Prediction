# Student Performance Predictor

Predict a student’s **final exam score** using **study hours, attendance, assignment scores, and exam scores**.  
Combines **rule-based scoring** and a **Linear Regression ML model**. Built with **Python**, **FastAPI**, and **scikit-learn**.

---

## Features

- Instant **final score prediction**  
- Calculates **letter grade** and **confidence**  
- **Interactive What-If slider** for study hours  
- Modern frontend with **gradient card layout**  
- AI-assisted guidance with **disclaimer**

---

## Setup & Run

```bash
# Clone project
git clone https://github.com/YOUR_USERNAME/student_performance_api.git
cd student_performance_api

# Install dependencies
pip install -r requirements.txt

# Train the model
python train_model.py

# Start FastAPI server
uvicorn app:app --reload
Open in browser: http://127.0.0.1:8000

Usage
Enter:

Study Hours per Week (0–20)

Attendance (%)

Assignment Score (%)

Exam Score (%)

Click Predict Score

View:

Final Score (%)

Grade (A–F)

Confidence

Use What-If slider to explore study hour impact

⚠️ Results are AI-assisted — guidance only

How It Works
Rule-based scoring:
Weights — Study: 20%, Attendance: 20%, Assignment: 30%, Exam: 30%

ML prediction: Linear Regression on study hours & attendance

Hybrid score: 70% rule-based + 30% ML

Confidence: Based on difference between rule-based and ML predictions

Project Structure
student_performance_api/
├── app.py              # Backend API
├── train_model.py      # Trains and saves model
├── student_model.pkl   # Linear Regression model
├── templates/
│   └── index.html      # Frontend with What-If slider
└── static/
    └── style.css       # CSS
Dependencies
Python 3.8+

FastAPI

Uvicorn

scikit-learn

pandas

joblib

Jinja2

Notes
AI-assisted results for guidance only

What-If slider allows exploration of study hours impact

Can deploy online with Render or Railway for a public URL