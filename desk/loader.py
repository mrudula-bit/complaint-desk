import pandas as pd
from pydantic import ValidationError

from desk.models import Complaint


def loaf_complaints(path):
    df = pd.read_csv(path, dtype=str).fillna("")
    good,  refused = [], []
    for row in df.to_dict(orient="records"):
        try:
            good.append(complaint)
        except ValidationError as e:
            refused.append((row, e))
    complaints = []
    for _, row in df.iterrows():
        try:
            complaint = Complaint(**row.to_dict())
            complaints.append(complaint)
        except ValidationError as e:
            print(f"Validation error for row {row.to_dict()}: {e}")
    return complaints
