import joblib
import os

# Load the trained vectorizer and model
VECTORIZER_PATH = os.path.join("models", "vectorizer.pkl")
MODEL_PATH = os.path.join("models", "sentiment_model.pkl")

vectorizer = joblib.load(VECTORIZER_PATH)
model = joblib.load(MODEL_PATH)

def predict_sentiment(text):
    """
    Input: raw/cleaned text
    Output: predicted sentiment (POSITIVE/NEGATIVE) and confidence
    """
    X = vectorizer.transform([text])
    pred = model.predict(X)[0]
    conf = model.predict_proba(X).max()  # highest probability among classes

    # Make consistent naming
    if pred.lower() == "positive":
        sentiment = "POSITIVE"
    elif pred.lower() == "negative":
        sentiment = "NEGATIVE"
    else:
        sentiment = "NEUTRAL"

    return sentiment, float(conf)
