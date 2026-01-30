DATA_PATH = "data/raw/feedback_sample.csv"
SENTIMENT_CLASSES = ["POSITIVE", "NEUTRAL", "NEGATIVE"]

ISSUE_CATEGORIES = {
    "PAYMENT": ["payment", "refund", "deducted", "charged"],
    "TECHNICAL": ["crash", "error", "bug", "issue"],
    "CONTENT": ["content", "video", "audio", "quality"],
    "ACCESS": ["login", "access", "locked", "account"]
}

PRIORITY_RULES = {
    ("NEGATIVE", "PAYMENT"): "HIGH",
    ("NEGATIVE", "ACCESS"): "HIGH",
    ("NEGATIVE", "TECHNICAL"): "MEDIUM",
    ("NEGATIVE", "CONTENT"): "MEDIUM",
    ("NEGATIVE", "GENERAL"): "MEDIUM",
    ("NEUTRAL", "PAYMENT"): "MEDIUM",
    ("NEUTRAL", "ACCESS"): "MEDIUM",
    ("NEUTRAL", "TECHNICAL"): "MEDIUM",
    ("NEUTRAL", "CONTENT"): "MEDIUM",
    ("NEUTRAL", "GENERAL"): "MEDIUM",
    ("POSITIVE", "PAYMENT"): "LOW",
    ("POSITIVE", "ACCESS"): "LOW",
    ("POSITIVE", "TECHNICAL"): "LOW",
    ("POSITIVE", "CONTENT"): "LOW",
    ("POSITIVE", "GENERAL"): "LOW"
}

RECOMMENDED_ACTIONS = {
    "HIGH": "Immediate support intervention",
    "MEDIUM": "Follow up within 24 hours",
    "LOW": "Monitor and log feedback"
}
