Student Performance Predictor

A web application that predicts a student’s final exam score based on study hours, attendance, and assignment scores, using a trained Linear Regression model. Built with Python, FastAPI, and scikit-learn.

Features

Predicts final exam scores instantly.

Clean, modern frontend with gradient background and card layout.

Fully functional local web app using FastAPI.

Setup & Run

Clone the project and navigate to it:

cd student_performance_api


Install dependencies:

pip install -r requirements.txt


Train the model:

python train_model.py


Start the FastAPI server:

uvicorn app:app --reload


Open the app in your browser:

http://127.0.0.1:8000

Usage

Enter study hours, attendance (%), and assignment score.

Click Predict Score.

View the predicted final exam score.

Project Structure
student_performance_api/
├── app.py              # Backend API
├── train_model.py      # Trains and saves the model
├── student_model.pkl   # Trained model
├── templates/
│   └── index.html      # Frontend HTML
└── static/
    └── style.css       # CSS for frontend

Dependencies

Python 3.8+

FastAPI

Uvicorn

scikit-learn

pandas

joblib

Jinja2