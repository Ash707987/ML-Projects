\# 🎓 Student Performance Prediction System



An end-to-end Machine Learning project that predicts a student's \*\*Math Score\*\* based on demographic and academic features. This project demonstrates the complete ML lifecycle, from data ingestion and preprocessing to model training, deployment, and cloud hosting.



\---



\## 📌 Project Overview



The goal of this project is to predict a student's mathematics performance using features such as:



\* Gender

\* Race/Ethnicity Group

\* Parental Level of Education

\* Lunch Type

\* Test Preparation Course

\* Reading Score

\* Writing Score



The project follows a production-style ML workflow and includes:



\* Data Ingestion Pipeline

\* Data Transformation Pipeline

\* Model Training Pipeline

\* Prediction Pipeline

\* Flask Web Application

\* Docker Containerization

\* AWS EC2 Deployment



\---



\## 🏗️ Project Architecture



```text

Dataset

&#x20;  │

&#x20;  ▼

Data Ingestion

&#x20;  │

&#x20;  ▼

Train/Test Split

&#x20;  │

&#x20;  ▼

Data Transformation

&#x20;  │

&#x20;  ▼

Feature Engineering

&#x20;  │

&#x20;  ▼

Model Training

&#x20;  │

&#x20;  ▼

Best Model Selection

&#x20;  │

&#x20;  ▼

Model Serialization

&#x20;  │

&#x20;  ▼

Prediction Pipeline

&#x20;  │

&#x20;  ▼

Flask Application

&#x20;  │

&#x20;  ▼

Docker Container

&#x20;  │

&#x20;  ▼

AWS EC2 Deployment

```



\---



\## 📂 Project Structure



```text

student-performance-ml-system/



│

├── artifacts/

│   ├── model.pkl

│   ├── preprocessor.pkl

│   ├── train.csv

│   └── test.csv

│

├── src/

│   ├── components/

│   │   ├── data\_ingestion.py

│   │   ├── data\_transformation.py

│   │   └── model\_trainer.py

│   │

│   ├── pipeline/

│   │   └── predict\_pipeline.py

│   │

│   ├── exception.py

│   ├── logger.py

│   └── utils.py

│

├── templates/

│   └── home.html

│

├── static/

│   └── style.css

│

├── app.py

├── requirements.txt

├── setup.py

└── README.md

```



\---



\## ⚙️ Technologies Used



\### Programming Language



\* Python 3.x



\### Data Processing



\* Pandas

\* NumPy



\### Machine Learning



\* Scikit-Learn

\* XGBoost

\* CatBoost



\### Model Serialization



\* Dill

\* Pickle



\### Web Framework



\* Flask



\### Deployment



\* Docker

\* AWS EC2



\### Version Control



\* Git

\* GitHub



\---



\## 📊 Dataset



The project uses the Student Performance Dataset containing academic and demographic information about students.



Target Variable:



```text

math score

```



Features:



```text

gender

race/ethnicity

parental level of education

lunch

test preparation course

reading score

writing score

```



\---



\## 🔄 Machine Learning Workflow



\### Data Ingestion



\* Reads raw dataset

\* Splits data into train and test sets

\* Stores processed files in artifacts directory



\### Data Transformation



\* Missing value handling

\* Numerical feature scaling

\* Categorical feature encoding

\* Feature preprocessing using Scikit-Learn Pipelines



\### Model Training



The following algorithms were evaluated:



\* Linear Regression

\* Ridge Regression

\* Lasso Regression

\* Decision Tree Regressor

\* Random Forest Regressor

\* Gradient Boosting Regressor

\* XGBoost Regressor

\* CatBoost Regressor



\### Best Performing Model



```text

Ridge Regression

```



\### Performance



```text

R² Score ≈ 0.88

```



The model explains approximately 88% of the variance in student mathematics scores.



\---



\## 🚀 Running Locally



\### Clone Repository



```bash

git clone https://github.com/your-username/student-performance-ml-system.git



cd student-performance-ml-system

```



\### Create Virtual Environment



```bash

python -m venv .venv

```



\### Activate Environment



Windows:



```bash

.venv\\Scripts\\activate

```



Linux/Mac:



```bash

source .venv/bin/activate

```



\### Install Dependencies



```bash

pip install -r requirements.txt

```



\### Run Application



```bash

python app.py

```



Open:



```text

http://localhost:5000

```



\---



\## 🐳 Docker Deployment



Build Docker Image:



```bash

docker build -t student-performance-app .

```



Run Container:



```bash

docker run -p 5000:5000 student-performance-app

```



Application:



```text

http://localhost:5000

```



\---



\## ☁️ AWS Deployment



The project can be deployed on AWS EC2 using Docker.



Deployment workflow:



```text

GitHub

&#x20;  │

&#x20;  ▼

AWS EC2

&#x20;  │

&#x20;  ▼

Docker Container

&#x20;  │

&#x20;  ▼

Flask Application

```



\---



\## 📈 Future Improvements



\* CI/CD Pipeline using GitHub Actions

\* Hyperparameter Tuning

\* Model Monitoring

\* Experiment Tracking with MLflow

\* Kubernetes Deployment

\* Automated Retraining Pipeline

\* Cloud Storage Integration



\---



\## 👨‍💻 Author



Ash



Engineering Student | Machine Learning Enthusiast



\---



\## ⭐ Acknowledgements



This project was built to gain hands-on experience with:



\* Machine Learning Engineering

\* Software Engineering Best Practices

\* Flask Development

\* Docker Containerization

\* AWS Cloud Deployment

\* End-to-End ML System Design



```

```



