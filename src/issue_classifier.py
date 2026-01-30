# src/issue_classifier.py

from src.config import ISSUE_CATEGORIES, PRIORITY_RULES, RECOMMENDED_ACTIONS

def detect_issue(text: str) -> str:
    """
    Detect issue category from text using keywords
    """
    text_lower = text.lower()
    for category, keywords in ISSUE_CATEGORIES.items():
        if any(word in text_lower for word in keywords):
            return category
    return "GENERAL"

def assign_priority(sentiment: str, issue_category: str) -> str:
    """
    Determine priority based on sentiment and issue type
    """
    return PRIORITY_RULES.get((sentiment, issue_category), "MEDIUM")

def recommended_action(priority: str) -> str:
    """
    Map priority to recommended business action
    """
    return RECOMMENDED_ACTIONS.get(priority, "Monitor")
