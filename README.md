🎓 Student Performance Prediction System

An end-to-end Machine Learning application that predicts student mathematics performance using demographic and academic attributes. Built with a production-style ML pipeline, Flask, Docker, and deployed on AWS EC2.










📖 Overview

This project demonstrates the complete lifecycle of deploying a machine learning model into a production-ready web application.

Given a student's demographic information and academic performance, the system predicts the expected Math Score using supervised machine learning.

The project includes:

End-to-end ML pipeline
Automated data preprocessing
Model training and evaluation
Prediction pipeline
Flask web application
Docker containerization
AWS EC2 deployment
🚀 Features
Predicts student mathematics scores in real time
Automated preprocessing using Scikit-Learn Pipelines
Evaluates multiple regression algorithms
Interactive Flask-based web interface
Containerized with Docker
Cloud deployment on AWS EC2
Modular and scalable project structure
🛠 Tech Stack
Category	Technologies
Language	Python
Machine Learning	Scikit-Learn, XGBoost, CatBoost
Data Processing	Pandas, NumPy
Backend	Flask
Model Serialization	Dill, Pickle
Deployment	Docker, AWS EC2
Version Control	Git, GitHub
📊 Model Performance

The project evaluates multiple regression algorithms, including:

Linear Regression
Ridge Regression
Lasso Regression
Decision Tree
Random Forest
Gradient Boosting
XGBoost
CatBoost
🏆 Best Model

Ridge Regression

Metric	Score
R² Score	0.88

The selected model explains approximately 88% of the variance in student mathematics scores.

⚙️ ML Pipeline
Dataset
   │
   ▼
Data Ingestion
   │
   ▼
Train/Test Split
   │
   ▼
Data Transformation
   │
   ▼
Feature Engineering
   │
   ▼
Model Training
   │
   ▼
Best Model Selection
   │
   ▼
Prediction Pipeline
   │
   ▼
Flask Application
   │
   ▼
Docker
   │
   ▼
AWS EC2
📂 Project Structure
student-performance-ml-system/
│
├── artifacts/
├── src/
│   ├── components/
│   ├── pipeline/
│   ├── logger.py
│   ├── utils.py
│   └── exception.py
│
├── templates/
├── static/
├── app.py
├── requirements.txt
└── README.md
▶️ Getting Started
Clone the repository
git clone https://github.com/your-username/student-performance-ml-system.git
cd student-performance-ml-system
Create a virtual environment
python -m venv .venv
Activate the environment

Windows

.venv\Scripts\activate

Linux / macOS

source .venv/bin/activate
Install dependencies
pip install -r requirements.txt
Run the application
python app.py

Open your browser at:

http://localhost:5000
🐳 Docker

Build the image:

docker build -t student-performance-app .

Run the container:

docker run -p 5000:5000 student-performance-app
☁️ Deployment

The application is deployed on AWS EC2 using Docker.

Deployment workflow:

GitHub
   │
   ▼
AWS EC2
   │
   ▼
Docker
   │
   ▼
Flask Application
📚 Key Learnings
Building production-style ML pipelines
Data preprocessing with Scikit-Learn Pipelines
Comparing multiple regression models
Model serialization and inference
Flask backend development
Docker containerization
AWS EC2 deployment
Writing modular, maintainable Python code
👤 Author

Ash
Computer Science Engineering Student
