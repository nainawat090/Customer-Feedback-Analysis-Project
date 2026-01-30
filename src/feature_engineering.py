from sklearn.feature_extraction.text import TfidfVectorizer

def build_tfidf(ngram_range=(1,1), max_features=5000):
    """
    Create TF-IDF vectorizer
    """
    return TfidfVectorizer(
        ngram_range=ngram_range,
        max_features=max_features,
        stop_words="english"
    )
