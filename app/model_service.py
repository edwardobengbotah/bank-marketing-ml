from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parents[1] / 'models' / 'bank_marketing_pipeline.joblib'
MODEL_VERSION = '1.0.0'
DEFAULT_THRESHOLD = 0.50

if not MODEL_PATH.exists():
    raise FileNotFoundError(f'Model not found: {MODEL_PATH}')

model = joblib.load(MODEL_PATH)

def predict_subscription(payload: dict, threshold: float = DEFAULT_THRESHOLD) -> dict:
    frame = pd.DataFrame([payload])
    probability = float(model.predict_proba(frame)[0, 1])
    prediction = int(probability >= threshold)
    return {
        'subscription_probability': round(probability, 6),
        'prediction': prediction,
        'threshold': threshold,
        'model_version': MODEL_VERSION,
    }