from fastapi import FastAPI, HTTPException
import pandas as pd
import os

from src.preprocessing.text_cleaner import clean_text
from src.issue_classifier import detect_issue, assign_priority, recommended_action
from src.sentiment_interface import predict_sentiment
from src.api_contract import FeedbackRequest, FeedbackResponse
from src.database import insert_feedback

app = FastAPI(
    title="Customer Feedback Analysis API",
    version="1.0"
)

RAW_DATA_PATH = "data/raw/feedback_sample.csv"


@app.post("/feedback/analyze", response_model=FeedbackResponse)
def analyze_feedback(request: FeedbackRequest):

    if not request.feedback_text.strip():
        raise HTTPException(status_code=400, detail="Feedback text cannot be empty")

    try:
        # 1️⃣ Store in MySQL
        insert_feedback(
            customer_id=request.customer_id,
            feedback_text=request.feedback_text
        )

        # 2️⃣ Append to CSV
        new_row = pd.DataFrame([{
            "customer_id": request.customer_id,
            "feedback_text": request.feedback_text,
            "feedback_source": request.feedback_source or "API"
        }])

        if os.path.exists(RAW_DATA_PATH):
            new_row.to_csv(RAW_DATA_PATH, mode="a", header=False, index=False)
        else:
            new_row.to_csv(RAW_DATA_PATH, index=False)

        # 3️⃣ NLP + ML Pipeline
        cleaned_text = clean_text(request.feedback_text)

        sentiment, confidence = predict_sentiment(cleaned_text)

        issue = detect_issue(cleaned_text)
        priority = assign_priority(sentiment, issue)
        action = recommended_action(priority)

        return FeedbackResponse(
            sentiment=sentiment,
            confidence=confidence,
            issue_category=issue,
            priority=priority,
            recommended_action=action
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
