import pandas as pd

def load_feedback_data(path):
    """
    Load customer feedback CSV file
    """
    return pd.read_csv(path)
