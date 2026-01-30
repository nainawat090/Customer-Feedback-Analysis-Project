from pydantic import BaseModel
from typing import Optional

class FeedbackRequest(BaseModel):
    """
    Input schema for feedback analysis API
    """
    feedback_text: str
    customer_id: Optional[int] = None
    feedback_source: Optional[str] = None

class FeedbackResponse(BaseModel):
    """
    Output schema for feedback analysis API
    """
    sentiment: str
    confidence: float
    issue_category: str
    priority: str
    recommended_action: str
