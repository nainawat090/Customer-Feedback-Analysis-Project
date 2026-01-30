📊 Customer Feedback Analysis System

A complete end-to-end NLP & Machine Learning project that analyzes customer feedback, predicts sentiment, categorizes issues, assigns business priority, and exposes everything through a FastAPI REST API with MySQL integration.

🚀 Project Features

✅ Text preprocessing using NLTK

✅ Sentiment Analysis using TF-IDF + Logistic Regression

✅ Issue categorization using rule-based NLP

✅ Business priority assignment logic

✅ Action recommendation engine

✅ REST API built with FastAPI

✅ Stores feedback in MySQL database

✅ Appends new data to CSV for future retraining

✅ Swagger UI for API testing

🧠 NLP & ML Pipeline

Raw Feedback Input

Text Cleaning

Lowercasing

Removing punctuation & stopwords

Lemmatization

Feature Engineering

TF-IDF Vectorization

Sentiment Prediction

Positive / Negative (extendable to Neutral)

Issue Detection

Payment

Access

Technical

General

Priority Assignment

HIGH / MEDIUM / LOW

Recommended Action Mapping

🏗 Project Structure
Customer-feedback-system/
│
├── src/
│   ├── api.py                    # FastAPI application
│   ├── api_contract.py           # Request & Response schemas
│   ├── database.py               # MySQL connection & insert logic
│   ├── sentiment_interface.py    # Model inference logic
│   ├── issue_classifier.py       # Issue + priority logic
│   └── preprocessing/
│       └── text_cleaner.py       # Text cleaning utilities
│
├── training/
│   └── train_model.py            # Model training script
│
├── models/
│   ├── vectorizer.pkl            # Saved TF-IDF vectorizer
│   └── sentiment_model.pkl       # Trained ML model
│
├── data/
│   ├── raw/
│   │   └── feedback_sample.csv   # Raw feedback data
│   └── processed/
│
├── notebooks/
│   └── sentiment_analysis.ipynb  # Experiments & evaluation
│
├── requirements.txt
├── README.md
└── .venv/

🛠 Tech Stack

Python 3.12

FastAPI

Scikit-learn

NLTK

Pandas

MySQL

Joblib

Uvicorn

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone <repo-url>
cd Customer-feedback-system

2️⃣ Create Virtual Environment
python -m venv .venv
.venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Download NLTK Resources
import nltk
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")

5️⃣ Setup MySQL Database
CREATE DATABASE customer_feedback;
USE customer_feedback;

CREATE TABLE feedback (
    feedback_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    feedback_text TEXT,
    feedback_source VARCHAR(50),
    created_date DATE
);


Update credentials in:

src/database.py

6️⃣ Train the Sentiment Model
python training/train_model.py


This will generate:

models/vectorizer.pkl
models/sentiment_model.pkl

7️⃣ Run the API
uvicorn src.api:app --reload

🌐 API Usage
Swagger UI
http://127.0.0.1:8000/docs

POST /feedback/analyze
Request
{
  "customer_id": 101,
  "feedback_text": "Great course and very helpful instructors",
  "feedback_source": "API"
}

Response
{
  "sentiment": "POSITIVE",
  "confidence": 0.91,
  "issue_category": "GENERAL",
  "priority": "LOW",
  "recommended_action": "Monitor"
}

📈 Business Logic Rules
Priority Mapping
Sentiment	Issue Type	Priority
NEGATIVE	Payment / Access	HIGH
NEGATIVE	Technical	MEDIUM
POSITIVE	Any	LOW
🧪 Model Evaluation

Accuracy

Classification Report

ROC-AUC (One-vs-Rest)

Evaluated inside:

notebooks/sentiment_analysis.ipynb

🔮 Future Enhancements

Add Neutral class properly

Use BERT / Transformer models

Dockerize the application

Add authentication

Dashboard using Streamlit

Automated retraining pipeline

👨‍💻 Author

Sourabh Nainawat
NLP & Machine Learning Enthusiast
Training: Regex Software Services