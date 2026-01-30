import pandas as pd
import joblib
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from src.preprocessing.text_cleaner import clean_text
from textblob import TextBlob

# 1️⃣ Load data
DATA_PATH = "data/raw/feedback_sample.csv"
df = pd.read_csv(DATA_PATH)

# 2️⃣ Clean text
df["cleaned_text"] = df["feedback_text"].apply(clean_text)

# 3️⃣ Create sentiment labels (if not present)
def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"

if "sentiment" not in df.columns:
    df["sentiment"] = df["cleaned_text"].apply(get_sentiment)

# 4️⃣ Vectorization
vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2)
)

X = vectorizer.fit_transform(df["cleaned_text"])
y = df["sentiment"]

# 5️⃣ Train model
model = LogisticRegression(max_iter=1000)
model.fit(X, y)

# 6️⃣ Save model
os.makedirs("models", exist_ok=True)
joblib.dump(vectorizer, "models/vectorizer.pkl")
joblib.dump(model, "models/sentiment_model.pkl")

print("✅ Model trained using feedback_sample.csv")
