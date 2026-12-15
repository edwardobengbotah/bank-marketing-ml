from fastapi import FastAPI

from app.model_service import MODEL_VERSION, predict_subscription
from app.schemas import PredictionRequest, PredictionResponse

app = FastAPI(
    title='Bank Marketing Prediction API',
    version=MODEL_VERSION,
    description='Portfolio API for a leakage-safe bank marketing response model.'
)

@app.get('/health')
def health() -> dict:
    return {'status': 'healthy', 'model_version': MODEL_VERSION}

@app.post('/predict', response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    result = predict_subscription(request.model_dump())
    return PredictionResponse(**result)
