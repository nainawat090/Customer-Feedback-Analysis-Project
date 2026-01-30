def assign_priority(sentiment, issue):
    if sentiment == "NEGATIVE" and issue in ["PAYMENT", "ACCESS"]:
        return "HIGH"
    elif sentiment == "NEGATIVE":
        return "MEDIUM"
    elif sentiment == "NEUTRAL":
        return "MEDIUM"
    else:
        return "LOW"
